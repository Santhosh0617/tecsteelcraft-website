#!/usr/bin/env python3
"""Turn media/original/* into web-ready files for the site.

  photos -> media/thumb/<name>.webp  (900 px wide, for the page)
            media/full/<name>.webp   (1920 px wide, for the full-screen viewer)
  videos -> media/video/<name>.mp4   (720p H.264, fast start)
            media/poster/<name>.webp (frame at 1 s, shown before the video loads)

<name> is the original file name with its dot replaced, e.g. TSC-01.jpg -> TSC-01-jpg.
Run from anywhere: python3 tools/convert-media.py  (needs Pillow and ffmpeg)
"""
import os, subprocess, sys
from PIL import Image, ImageOps

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "media")
src = os.path.join(root, "original")
for d in ("thumb", "full", "video", "poster"):
    os.makedirs(os.path.join(root, d), exist_ok=True)

def name(f):
    b, e = os.path.splitext(f)
    return f"{b}-{e[1:]}"

def save(im, w, path, q):
    im = im.copy()
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(path, "WEBP", quality=q, method=6)

only = set(sys.argv[1:])
for f in sorted(os.listdir(src)):
    if only and f not in only:
        continue
    p, n = os.path.join(src, f), name(f)
    ext = f.lower().rsplit(".", 1)[-1]
    try:
        if ext in ("jpg", "jpeg", "png", "webp"):
            im = ImageOps.exif_transpose(Image.open(p))
            im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
            save(im, 900, os.path.join(root, "thumb", n + ".webp"), 74)
            save(im, 1920, os.path.join(root, "full", n + ".webp"), 80)
        elif ext == "mp4":
            out = os.path.join(root, "video", n + ".mp4")
            if not os.path.exists(out):
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p,
                    "-vf", "scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))'",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", out], check=True)
            pos = os.path.join(root, "poster", n + ".png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", out,
                "-frames:v", "1", "-vf", "scale='min(900,iw)':-2", pos], check=True)
            save(Image.open(pos).convert("RGB"), 900, pos[:-4] + ".webp", 74)
            os.remove(pos)
        else:
            continue
        print("ok  ", f)
    except Exception as e:
        print("FAIL", f, e)
