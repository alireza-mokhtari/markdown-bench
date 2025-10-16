import java.io.*;
import com.vladsch.flexmark.parser.Parser;
import com.vladsch.flexmark.util.options.MutableDataSet;
import com.vladsch.flexmark.html.HtmlRenderer;

public class Runner {
    public static void main(String[] args) throws Exception {
        for (String a : args) {
            if ("--version".equals(a)) {
                System.out.println("flexmark");
                return;
            }
        }
        MutableDataSet options = new MutableDataSet();
        Parser parser = Parser.builder(options).build();
        HtmlRenderer renderer = HtmlRenderer.builder(options).build();
        String md = new String(System.in.readAllBytes());
        System.out.print(renderer.render(parser.parse(md)));
    }
}
