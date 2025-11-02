import java.io.*;
import java.util.*;

public class YangParser {
    public static List<String> extractNodes(String filePath) {
        List<String> nodes = new ArrayList<>();
        try (BufferedReader br = new BufferedReader(new FileReader(filePath))) {
            String line;
            while ((line = br.readLine()) != null) {
                line = line.trim();
                if (line.startsWith("container") || line.startsWith("leaf") || line.startsWith("list")) {
                    nodes.add(line);
                }
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
        return nodes;
    }
}
