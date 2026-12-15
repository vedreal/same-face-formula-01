#!/usr/bin/env python3
"""Write the reusable same-face image formula to /output/entry.txt (stdlib only)."""
import os

ENTRY = """ONE FORMULA, SAME FACE
F FACE LOCK (verbatim; swap F=new cast): Mara 34, long-oval face, high cheekbones, almond dark-brown eyes 1 eye-width apart, straight thick brows, narrow straight nose, full lower lip, chin cleft, warm-olive freckled skin, mole under left eye, black centre-part bob behind ears.
S STYLE+LIGHT (verbatim): photoreal, muted teal-amber, 35mm grain, skin texture, high contrast, soft shadows; 5500K key camera-left 45deg, amber rim right, no flash.
TEMPLATE: F+S+{scene=rain cafe}+{pose=3/4, chin level}+{wardrobe=rust coat}+{camera=85mm eye-level f/2.8}; negative: face/hair/age change, extra people, plastic skin.
SCENES F+S unchanged: 1 rain cafe, rust coat, cup, gaze in. 2 dawn market, denim jacket, oranges, 3/4 profile. 3 library, cream sweater, reaching book, low angle.
CHECK pass/fail: mole/freckles/eye-spacing exact? bob/hairline same? key-left/rim-right/5500K? teal-amber, no palette creep? matched eyes, 5-finger hands? Any no=reject; rerun seed+F+S, change 1 slot.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
