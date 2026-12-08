#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the production formula for AI animation video of Milo the Orange
Cat and the Rain Lantern to /output/entry.txt (1-1000 UTF-8 chars).
"""

import os

ENTRY = (
    "MILO FORMULA \u2014 prompt template: [SHOT] orange tabby Milo, round face, "
    "big amber eyes, cream belly, red scarf; rainy night street, warm "
    "paper-lantern glow; [ACTION]; [CAMERA]; [LIGHT]; soft 3D Pixar-like, "
    "teal-blue rain, amber lantern light, 24fps, 16:9. LOCK: paste this exact "
    "cat block in every prompt; seed 42; same reference image. SOUND: rain "
    "loop -18dB, lantern hum 220Hz sine -24dB, piano motif C major, no "
    "dialogue, one meow in S3. WORKFLOW: 1) storyboard 6 scenes 2) Midjourney "
    "v6 stills, seed 42 3) Runway Gen-4 image-to-video, 5s/scene, motion 5 "
    "4) Topaz upscale 4K 5) DaVinci teal-amber grade, grain 15 6) QC "
    "frame-match vs ref. SCENES: S1 rainy street, Milo finds lantern; S2 "
    "lantern lights, hum rises; S3 Milo carries it home; S4 storm, lantern "
    "flickers; S5 Milo shields the flame; S6 dawn, lantern glows gold, Milo "
    "asleep beside it. Same cat, same rain, same hum, every scene."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
