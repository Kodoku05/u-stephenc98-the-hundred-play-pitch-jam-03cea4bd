"""Write the deterministic Gravity Post pitch."""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    lines = [
        "Name: Gravity Post",
        "Hook: You are the only courier on a tiny planet where every parcel you deliver stays in orbit forever, becoming tomorrow's bridge, obstacle, or slingshot.",
        "Core loop: In the first 30 seconds you fling your courier off the launch hill, ride gravity slingshots around two moons, and drop three parcels onto glowing rooftops before the 90-second sunset ends your shift.",
        "Why replay: Your delivered parcels persist and reshape every later route, each run drafts one of three new moons that bend gravity differently, and racing your ghost courier unlocks heavier parcels that swing wider and score more.",
    ]
    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    # Join without a final newline to preserve the exact four-line payload.
    (output_dir / "entry.txt").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
