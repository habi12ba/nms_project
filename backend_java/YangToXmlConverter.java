import java.io.*;
import javax.xml.parsers.*;
import javax.xml.transform.*;
import javax.xml.transform.dom.DOMSource;
import javax.xml.transform.stream.StreamResult;
import org.w3c.dom.*;

public class YangToXmlConverter {

    public static void convertToXML(String inputPath, String outputPath) {
        try {
            // Create XML document
            DocumentBuilderFactory docFactory = DocumentBuilderFactory.newInstance();
            DocumentBuilder docBuilder = docFactory.newDocumentBuilder();
            Document doc = docBuilder.newDocument();

            Element root = doc.createElement("YANGModel");
            doc.appendChild(root);

            try (BufferedReader br = new BufferedReader(new FileReader(inputPath))) {
                String line;
                while ((line = br.readLine()) != null) {
                    line = line.trim();
                    if (line.startsWith("container") || line.startsWith("leaf") || line.startsWith("list")) {
                        String[] parts = line.split(" ");
                        if (parts.length > 1) {
                            Element node = doc.createElement(parts[0]);
                            node.appendChild(doc.createTextNode(parts[1].replace("{", "").replace(";", "")));
                            root.appendChild(node);
                        }
                    }
                }
            }

            // Write XML file
            TransformerFactory transformerFactory = TransformerFactory.newInstance();
            Transformer transformer = transformerFactory.newTransformer();
            transformer.setOutputProperty(OutputKeys.INDENT, "yes");
            DOMSource source = new DOMSource(doc);
            StreamResult result = new StreamResult(new File(outputPath));
            transformer.transform(source, result);

            System.out.println("✅ YANG converted to XML successfully: " + outputPath);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    // Main method to run from command line
    public static void main(String[] args) {
        if (args.length < 2) {
            System.out.println("Usage: java YangToXmlConverter <input.yang> <output.xml>");
            return;
        }
        convertToXML(args[0], args[1]);
    }
}
