from contextlab.pack import build_pack, estimate_tokens

def test_estimate_tokens_returns_zero_for_blank_text():
    assert estimate_tokens("   ") == 0

def test_build_pack_reads_files(tmp_path):
    path = tmp_path / "note.md"
    path.write_text("hello world", encoding="utf-8")
    pack = build_pack([path], budget=100)
    assert pack.items[0].text == "hello world"
    assert pack.tokens > 0
