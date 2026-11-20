from pathlib import Path

WORKSPACE = Path(__file__).parent /"workspace"

def list_workspace_files():
    names = []

    for item in WORKSPACE.iterdir():
        if item.is_file():
            file_name=item.name
            names.append(file_name)
    return names

def read_workspace_file(filename):
    workspace_root = WORKSPACE.resolve()
    file_path = (WORKSPACE / filename).resolve()

    # 1. 越界检查
    if not file_path.is_relative_to(workspace_root):
        return "拒绝访问：超出工作区"

    # 2. 不存在检查
    if not file_path.exists():
        return "文件不存在"

    # 3. 普通文件检查
    if not file_path.is_file():
        return "目标不是普通文件"

    # 4. 文件类型检查
    if file_path.suffix != ".txt":
        return "不支持的文件类型"
    
    # 5. 正常读取
    try:
        content = file_path.read_text(encoding="utf-8")
        return content

    except (OSError, UnicodeError) as error:
        return f"文件读取失败({type(error).__name__})"

def search_workspace_file(keyword: str) -> list[str]:
    matches = []

    for item in WORKSPACE.iterdir():
        if item.is_file():
            file_name = item.name
            if keyword.lower() in file_name.lower():
                matches.append(file_name)

    return matches