from pathlib import Path

folder = Path("workspace")

try:
    content = folder.read_text(encoding="utf-8")
    print(content)

except PermissionError:
    print("读取失败:没有权限读取该目标")