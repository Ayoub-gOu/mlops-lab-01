import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


def test_pipeline_utils_importable():
    import pipeline_utils  # noqa: F401