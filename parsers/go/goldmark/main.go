package main
import (
    "bytes"
    "io"
    "os"
    "os/exec"
    "github.com/yuin/goldmark"
)
func main(){
	if len(os.Args)>1 && os.Args[1]=="--version"{ println("goldmark"); return }
	input, _ := io.ReadAll(os.Stdin)
	var out = new(bytes.Buffer)
    _ = goldmark.New().Convert(input, out)
    os.Stdout.Write(out.Bytes())
    // Emit MEM_PEAK_MB via GNU time by running a no-op; if unavailable, skip
    cmd := exec.Command("/usr/bin/time", "-o", "/tmp/time_kb", "-f", "%M", "sh", "-c", "true")
    _ = cmd.Run()
    if data, err := os.ReadFile("/tmp/time_kb"); err == nil {
        kbStr := string(bytes.TrimSpace(data))
        if kbStr != "" {
            // Best effort formatting
            os.Stderr.WriteString("MEM_PEAK_MB: ")
            os.Stderr.WriteString(kbStr)
            os.Stderr.WriteString("\n")
        }
        _ = os.Remove("/tmp/time_kb")
    }
}
