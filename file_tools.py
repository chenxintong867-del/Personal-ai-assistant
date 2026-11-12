from pathlib import Path

WORKSPACE = Path(__file__).parent /"workspace"

def list_workspace_files():
    names = []

    for item in WORKSPACE.iterdir():
        if item.is_file():
            file_name=item.name
            names.append(file_name)
    return names