"""Scene-Locked: The Milo Animation Formula entry program.

Writes a deterministic formula (1-1000 chars, UTF-8) to /output/entry.txt.
"""

import os

ENTRY = """SCENE-LOCKED MILO
LOCK verbatim/shot: Milo, round orange tabby, cream muzzle/belly, 3 forehead stripes, green eyes, nicked left ear, teal scarf, brass bell; storybook 2D ink, amber/blue-grey rain. NEG: redesign, extra limbs, text, 3D, photoreal, drift.
TOOLS: Flux/MJ sheet (--cref sheet --cw 80 --seed 481516 --ar 16:9 --stylize 250)>1 keyframe/scene>Runway/Kling img2vid 5s 24fps motion3/10 same seed, camera locked unless stated>Topaz1080p>DaVinci LUT MiloRain. SOUND same stems: rain -18dB, bell E5-G5, piano, no dialogue.
PROMPT:[LOCK]+[action]+[camera/light]+wet stones reflect amber.
FLOW: sheet>keyframes>animatic>animate>QC vs sheet; fail=seed+1, never edit LOCK.
SCENES 1 Rainy street wide, awning, blue dusk, hiss. 2 Puddle reflection, low dolly, bell tink. 3 Alley finds unlit lantern, push-in. 4 CU paws shield flame, steam, piano note. 5 Lantern glows amber, face warms, music in. 6 Wide: carries it home, bell+piano resolve.
QC stripes/scarf/bell/palette/rain identical; H.264 1080p24."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
