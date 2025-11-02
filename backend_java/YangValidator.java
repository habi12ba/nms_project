import java.io.*;

public class YangValidator {
    public static boolean validateYangFile(String filePath) {
        File file = new File(filePath);
        if (!file.exists() || !file.getName().endsWith(".yang")) {
            System.out.println("Invalid YANG file path or extension!");
            return false;
        }
        try (BufferedReader br = new BufferedReader(new FileReader(file))) {
            String line;
            int braces = 0;
            while ((line = br.readLine()) != null) {
                line = line.trim();
                if (line.contains("{")) braces++;
                if (line.contains("}")) braces--;
                if (braces < 0) {
                    System.out.println("Syntax error: Extra closing brace found!");
                    return false;
                }
            }
            if (braces != 0) {
                System.out.println("Syntax error: Missing braces!");
                return false;
            }
        } catch (IOException e) {
            e.printStackTrace();
            return false;
        }
        System.out.println("YANG file is syntactically valid!");
        return true;
    }
}
