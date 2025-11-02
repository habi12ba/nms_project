import java.io.*;
import org.json.simple.JSONObject;
import org.json.simple.JSONArray;

public class YangToJsonConverter {

    public static void convertToJSON(String inputPath, String outputPath) {
        JSONArray nodeArray = new JSONArray();
        try (BufferedReader br = new BufferedReader(new FileReader(inputPath))) {
            String line;
            while ((line = br.readLine()) != null) {
                line = line.trim();
                if (line.startsWith("container") || line.startsWith("leaf") || line.startsWith("list")) {
                    JSONObject obj = new JSONObject();
                    String[] parts = line.split(" ");
                    if (parts.length > 1) {
                        obj.put("type", parts[0]);
                        obj.put("name", parts[1].replace(";", "").replace("{", ""));
                        nodeArray.add(obj);
                    }
                }
            }
        } catch (IOException e) {
            e.printStackTrace();
        }

        JSONObject root = new JSONObject();
        root.put("nodes", nodeArray);

        try (FileWriter file = new FileWriter(outputPath)) {
            file.write(root.toJSONString());
            System.out.println("✅ YANG converted to JSON successfully: " + outputPath);
        } catch (IOException e) {
            e.printStackTrace();
        }
    }

    // 👇 ADD THIS MAIN METHOD
    public static void main(String[] args) {
        if (args.length < 2) {
            System.out.println("Usage: java YangToJsonConverter <input.yang> <output.json>");
            return;
        }
        String inputPath = args[0];
        String outputPath = args[1];
        convertToJSON(inputPath, outputPath);
    }
}
