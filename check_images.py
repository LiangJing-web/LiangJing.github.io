from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit


class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            src = dict(attrs).get("src")
            if src:
                self.images.append((self.getpos()[0], src))


root = Path(__file__).resolve().parent

# 记录实际文件名，包括大小写
files = {
    path.relative_to(root).as_posix()
    for path in root.rglob("*")
    if path.is_file() and ".git" not in path.parts
}

for html_file in root.rglob("*.html"):
    if ".git" in html_file.parts:
        continue

    parser = ImageParser()
    parser.feed(html_file.read_text(encoding="utf-8"))

    for line, src in parser.images:
        url = urlsplit(src)

        if url.scheme or url.netloc:
            continue

        target = (html_file.parent / unquote(url.path)).resolve()

        if not target.is_relative_to(root):
            continue

        relative_path = target.relative_to(root).as_posix()

        if relative_path not in files:
            print(f"\n❌ {html_file.relative_to(root)}, line {line}")
            print(f"   Incorrect path: {src}")

            matches = [
                name for name in files
                if name.lower() == relative_path.lower()
            ]

            for match in matches:
                print(f"   Actual file: {match}")

print("\nCheck completed!")