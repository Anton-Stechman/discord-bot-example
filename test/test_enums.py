from bot.enums import ClipType


def test_clip_type_values():
    assert ClipType.HIGHLIGHT.value == "Highlight"
    assert ClipType.FAIL.value == "Fail"
    assert ClipType.WOWSERS.value == "Wowsers!"


def test_clip_type_members():
    members = [e.name for e in ClipType]
    assert "HIGHLIGHT" in members
    assert "FAIL" in members
    assert "WOWSERS" in members


def test_clip_type_count():
    assert len(ClipType) == 3
