package main
import (
	"io"
	"os"
	bf "github.com/russross/blackfriday/v2"
)
func main(){
	if len(os.Args)>1 && os.Args[1]=="--version"{ println("blackfriday"); return }
	input, _ := io.ReadAll(os.Stdin)
	html := bf.Run(input)
	os.Stdout.Write(html)
}
