from flask import Flask, render_template, request
import subprocess, os, json

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

JAVA_PATH = "../backend_java"
JAR_PATH = os.path.join(JAVA_PATH, "json-simple-1.1.1.jar")


# 🏠 Home route – Upload Page
@app.route('/')
def index():
    return render_template("index.html")


# 📤 Upload and Validate Route
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "⚠️ No file part!"
    file = request.files['file']
    if file.filename == '':
        return "⚠️ No selected file!"

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Define output JSON and XML paths
    output_json = os.path.join(JAVA_PATH, "output.json")
    output_xml = os.path.join(JAVA_PATH, "output.xml")

    # Run Java JSON converter
    cmd_json = [
        "java", "-cp",
        f"{JAVA_PATH};{JAR_PATH}",
        "YangToJsonConverter",
        filepath, output_json
    ]

    # Run Java XML converter (optional)
    cmd_xml = [
        "java", "-cp",
        f"{JAVA_PATH};{JAR_PATH}",
        "YangToXmlConverter",
        filepath, output_xml
    ]

    try:
        subprocess.run(cmd_json, check=True)
        subprocess.run(cmd_xml, check=True)
    except subprocess.CalledProcessError as e:
        return f"<h3>❌ Error running Java program:</h3><pre>{e}</pre>"

    # Read JSON output and display beautifully
    if os.path.exists(output_json):
        with open(output_json, "r") as f:
            json_data = f.read()

        # ✅ Enhanced UI for JSON Output Page
        return f"""
        <!DOCTYPE html>
        <html lang='en'>
        <head>
        <meta charset='UTF-8'>
        <meta name='viewport' content='width=device-width, initial-scale=1.0'>
        <title>✅ YANG File Validated and Converted</title>
        <style>
            body {{
                font-family: 'Poppins', sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: #fff;
                text-align: center;
                padding: 50px;
                margin: 0;
            }}
            .container {{
                background: #fff;
                color: #000;
                width: 85%;
                margin: 0 auto;
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.3);
            }}
            h2 {{
                color: #2c3e50;
                margin-bottom: 20px;
                font-size: 2rem;
            }}
            a {{
                display: inline-block;
                margin: 10px;
                padding: 12px 24px;
                border-radius: 8px;
                text-decoration: none;
                font-weight: 600;
                transition: 0.3s;
            }}
            a:first-of-type {{
                background: #4CAF50;
                color: white;
            }}
            a:last-of-type {{
                background: #5563DE;
                color: white;
            }}
            a:hover {{
                opacity: 0.85;
            }}
            pre {{
                background: #1e1e1e;
                color: #00e676;
                text-align: left;
                font-size: 1.3rem; /* ✅ Large and clear text */
                padding: 25px;
                border-radius: 10px;
                overflow-x: auto;
                margin-top: 30px;
                font-family: 'Courier New', monospace;
                line-height: 1.8;
                white-space: pre-wrap;
                word-wrap: break-word;
            }}
        </style>
        </head>
        <body>
            <div class='container'>
                <h2>✅ YANG File Validated and Converted</h2>
                <a href='/tree'>🌳 View Hierarchy</a>
                <a href='/download/xml'>⬇ Download XML</a>
                <pre>{json.dumps(json.loads(json_data), indent=4)}</pre>
            </div>
        </body>
        </html>
        """
    else:
        return "❌ Failed to generate output.json"


# 🌳 Show JSON Tree Structure
@app.route('/tree')
def show_tree():
    java_path = "../backend_java"
    output_json = os.path.join(java_path, "output.json")

    if not os.path.exists(output_json):
        return "<h3>⚠️ No JSON file found! Upload a .yang file first.</h3>"

    with open(output_json, "r") as f:
        data = json.load(f)

    return render_template("tree.html", json_data=data)


# 📥 Download XML Output
@app.route('/download/xml')
def download_xml():
    xml_path = os.path.join(JAVA_PATH, "output.xml")
    if not os.path.exists(xml_path):
        return "<h3>⚠️ XML file not found. Upload and convert a .yang file first.</h3>"
    with open(xml_path, "r") as f:
        xml_data = f.read()
    return f"""
    <h2>📄 XML Output</h2>
    <a href="/" style='background:#4CAF50;color:white;padding:10px 20px;border-radius:5px;text-decoration:none;'>⬅ Back</a>
    <pre style="background:#272822;color:#f8f8f2;padding:15px;border-radius:10px;overflow-x:auto;">{xml_data}</pre>
    """


if __name__ == '__main__':
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(debug=True)
