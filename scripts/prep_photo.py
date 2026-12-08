import sys
import cv2
import numpy as np
from PIL import Image

src = sys.argv[1] if len(sys.argv) > 1 else "source-photo.jpg"

img_pil = Image.open(src).convert("RGBA")
img_pil.thumbnail((600, 600))
rgba = np.array(img_pil)
alpha = rgba[:, :, 3]

if alpha.min() == 255:
    bgr = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2BGR)
    h, w = bgr.shape[:2]
    mask = np.zeros((h, w), np.uint8)
    rect = (int(w * 0.08), int(h * 0.05), int(w * 0.84), int(h * 0.92))
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(bgr, mask, rect, bgd, fgd, 5, cv2.GC_INIT_WITH_RECT)
    fg_mask = np.where((mask == 2) | (mask == 0), 0.0, 1.0).astype(np.float32)
    fg_mask = cv2.GaussianBlur(fg_mask, (5, 5), 0)
else:
    fg_mask = alpha.astype(np.float32) / 255.0

gray = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2GRAY)
clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
enhanced = clahe.apply(gray).astype(np.float32)

composited = (enhanced * fg_mask + 255.0 * (1.0 - fg_mask)).astype(np.uint8)
Image.fromarray(composited).save("source-prepped.png")
print("Saved source-prepped.png")
