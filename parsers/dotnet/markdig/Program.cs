using System;
using System.IO;
using System.Diagnostics;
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

        // Emit MEM_PEAK_MB to stderr using /proc/self/status VmHWM if present,
        // else fallback to PeakWorkingSet64. Best-effort; ignore errors.
        try
        {
            double? mb = null;
            try
            {
                var statusPath = "/proc/self/status";
                if (File.Exists(statusPath))
                {
                    foreach (var line in File.ReadLines(statusPath))
                    {
                        if (line.StartsWith("VmHWM:"))
                        {
                            var parts = line.Split(' ', StringSplitOptions.RemoveEmptyEntries);
                            if (parts.Length >= 2 && double.TryParse(parts[1], out var kb))
                            {
                                mb = kb / 1024.0;
                            }
                            break;
                        }
                    }
                }
            }
            catch { }

            if (mb == null)
            {
                using var proc = Process.GetCurrentProcess();
                // PeakWorkingSet64 is in bytes
                mb = proc.PeakWorkingSet64 / (1024.0 * 1024.0);
            }

            if (mb != null)
            {
                Console.Error.WriteLine($"MEM_PEAK_MB: {mb.Value:F1}");
            }
        }
        catch { }

        return 0;
    }
}
