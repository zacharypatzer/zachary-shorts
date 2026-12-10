#!/usr/bin/env python3
"""1280x720 YouTube thumbnail from a square cover: full cover centered, blurred cover fills the sides.
usage: thumb_from_cover.py cover.(png|jpg) out.jpg"""
import sys
from PIL import Image, ImageFilter, ImageEnhance
c = Image.open(sys.argv[1]).convert('RGB')
bg = c.resize((1280, 1280), Image.LANCZOS).crop((0, 280, 1280, 1000)).filter(ImageFilter.GaussianBlur(28))
bg = ImageEnhance.Brightness(bg).enhance(0.55)
fg = c.resize((720, 720), Image.LANCZOS)
bg.paste(fg, (280, 0))
bg.save(sys.argv[2], quality=92)
