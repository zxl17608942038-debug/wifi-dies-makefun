import os
from pathlib import Path

TEXT = "When Wi-Fi dies, I hold a tiny router funeral, hotspot my phone, and declare it luxury camping with snacks."

def main():
    assert len(TEXT) <= 140, len(TEXT)
    assert TEXT.count(".") == 1 and TEXT.endswith(".")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(len(TEXT))

if __name__ == "__main__":
    main()
