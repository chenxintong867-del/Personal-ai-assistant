import pytest
import file_tools

from file_tools import read_workspace_file, search_workspace_file, list_workspace_files

@pytest.fixture(autouse=True)
def use_temp_workspace(tmp_path, monkeypatch):
    monkeypatch.setattr(file_tools, "WORKSPACE", tmp_path)


def test_temporary_file(tmp_path):
    test_file = tmp_path / "sample.txt"
    test_file.write_text("Hello Agent", encoding="utf-8")

    result = read_workspace_file("sample.txt")  
    assert result == "Hello Agent"

def test_reject_outside_workspace():
    result = read_workspace_file("../hello_world.py")
    assert result == "拒绝访问：超出工作区"

def test_file_not_found():
    result = read_workspace_file("missing.txt")
    assert result == "文件不存在"

def test_reject_directory():
    result = read_workspace_file(".")
    assert result == "目标不是普通文件"

def test_reject_unsupported_file(tmp_path):
    test_file = tmp_path / "example.py"
    test_file.write_text("123456", encoding="utf-8")

    result = read_workspace_file("example.py")
    assert result == "不支持的文件类型"

def test_invalid_encoding(tmp_path):
    test_file = tmp_path / "bad_encoding.txt"
    test_file.write_bytes(b"\xff")

    result = read_workspace_file("bad_encoding.txt")
    assert result == "文件读取失败(UnicodeDecodeError)"

def test_search_case_insensitive(tmp_path):
    test_file = tmp_path / "Python_Notes.txt"
    test_file.write_text("测试内容", encoding ="utf-8")

    result = search_workspace_file("python")
    assert result == ["Python_Notes.txt"]

def test_search_no_match(tmp_path):
    test_file = tmp_path / "notes.txt"
    test_file.write_text("test", encoding="utf-8")

    result = search_workspace_file("python")
    assert result == []

def test_list_files(tmp_path):
    test_file = tmp_path / "notes.txt"
    test_file.write_text("Hello", encoding="utf-8")
    test_dir = tmp_path / "subdir"
    test_dir.mkdir()

    result = list_workspace_files()
    assert result == ["notes.txt"]

def test_list_missing_workspace(tmp_path, monkeypatch):
    missing_dir = tmp_path / "missing_wrkspace"

    monkeypatch.setattr(file_tools, "WORKSPACE", missing_dir)

    with pytest.raises(FileNotFoundError):
        list_workspace_files()