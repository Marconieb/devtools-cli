from devtools_cli.analysis import analyze_project

def test_analysis(tmp_path):
    (tmp_path / "main.py").write_text("print('hello')")
    (tmp_path / "README.md").write_text("# demo")
    ignored = tmp_path / ".venv"
    ignored.mkdir()
    (ignored / "hidden.py").write_text("ignored")
    result = analyze_project(tmp_path)
    assert result["file_count"] == 2
    assert result["extensions"] == {".md": 1, ".py": 1}
