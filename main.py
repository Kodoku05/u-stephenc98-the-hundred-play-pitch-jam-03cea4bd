import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
lines = [
    "Name: Gravity Post",
    "Hook: You are the only courier on a tiny planet where every parcel you deliver stays in orbit forever, becoming tomorrow's bridge, obstacle, or slingshot.",
    "Core loop: In the first 30 seconds you fling your courier off the launch hill, ride gravity slingshots around two moons, and drop three parcels onto glowing rooftops before the 90-second sunset ends your shift.",
    "Why replay: Your delivered parcels persist and reshape every later route, each run drafts one of three new moons that bend gravity differently, and racing your ghost courier unlocks heavier parcels that swing wider and score more.",
]
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write("\n".join(lines))
