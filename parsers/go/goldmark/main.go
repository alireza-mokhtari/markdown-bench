package main
import (
	"bytes"
	"io"
	"os"
	"github.com/yuin/goldmark"
)
func main(){
	if len(os.Args)>1 && os.Args[1]=="--version"{ println("goldmark"); return }
	input, _ := io.ReadAll(os.Stdin)
	var out = new(bytes.Buffer)
	_ = goldmark.New().Convert(input, out)
	os.Stdout.Write(out.Bytes())
}
