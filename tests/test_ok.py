from pathlib import Path


def test_marker_absent() -> None:
    assert not Path("FAIL").exists()
