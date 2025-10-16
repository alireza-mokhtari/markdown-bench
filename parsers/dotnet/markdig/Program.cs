using System;
using System.IO;
using Markdig;

class Program
{
    static int Main(string[] args)
    {
        if (Array.Exists(args, a => a == "--version"))
        {
            Console.WriteLine("markdig runner");
            return 0;
        }
        string md = Console.In.ReadToEnd();
        string html = Markdown.ToHtml(md);
        Console.Out.Write(html);
        return 0;
    }
}
