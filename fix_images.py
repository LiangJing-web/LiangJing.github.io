from pathlib import Path
import os
import re

root = Path(__file__).resolve().parent

# 获取实际图片路径
files = {
    path.relative_to(root).as_posix().lower():
    path.relative_to(root).as_posix()
    for path in root.rglob("*")
    if path.is_file() and ".git" not in path.parts
}

# 遍历所有 HTML 文件
for html_file in root.rglob("*.html"):

    if ".git" in html_file.parts:
        continue

    content = html_file.read_text(encoding="utf-8")

    def fix_path(match):
        src = match.group(2)

        if src.startswith(("http:", "https:", "data:", "//")):
            return match.group(0)

        target = (html_file.parent / src).resolve()

        if not target.is_relative_to(root):
            return match.group(0)

        relative_path = target.relative_to(root).as_posix()

        actual = files.get(relative_path.lower())

        if actual and actual != relative_path:
            correct_path = os.path.relpath(
                root / actual, html_file.parent
            ).replace(os.sep, "/")

            print(f"Fixed: {src} -> {correct_path}")

            return f'src={match.group(1)}{correct_path}{match.group(1)}'

        return match.group(0)

    updated = re.sub(
        r"""src=(["'])(.*?)\1""",
        fix_path,
        content
    )

    if updated != content:
        html_file.write_text(updated, encoding="utf-8")

print("Image path repair completed!")