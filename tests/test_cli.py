from contextlab.cli import main

def test_cli_outputs_json(tmp_path, capsys):
    path = tmp_path / "note.md"
    path.write_text("hello world", encoding="utf-8")
    assert main([str(path), "--json"]) == 0
    assert '"tokens"' in capsys.readouterr().out
