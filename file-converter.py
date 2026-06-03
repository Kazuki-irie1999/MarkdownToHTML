import markdown
import sys
import os

def exist_check_path(path):
    if not os.path.isfile(path):
        print("inputfileが存在しません")
        sys.exit(1)


def main():
    if len(sys.argv) < 2:
        print("引数がたりません")
        sys.exit(1)
    
    comand = sys.argv[1]
    
    exist_check_path(sys.argv[2])

    if comand == "markdown":
        inputpath = sys.argv[2]
        outputpath = sys.argv[3]

        

        with open(inputpath,"r",encoding="utf-8") as f:
            markdown_content = f.read()
            html_content = markdown.markdown(markdown_content,extensions=["tables"])
       
        with open(outputpath,"w",encoding="utf-8") as f:
            f.write(html_content)

        


if __name__ == "__main__":
    main()