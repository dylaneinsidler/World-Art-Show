"""Dylan's World Art Show's Desktop icon, in the style of all of Dylan's apps since 2026-12-20 (the December 2 daily apps' look):
the app's own colour in a rounded square, with one picture from Windows' emoji font (Segoe UI Emoji) in the middle.
It also makes icons/icon-180.png, icons/icon-192.png, icons/icon-512.png, in the same look.
Run it with the PC's own Python (it has Pillow): python tools\\make-icon.py"""
import os
from PIL import Image, ImageDraw, ImageFont

EMOJI = '\U0001F5BC\uFE0F'
COLOUR = '#c9962b'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'art.ico')


def icon(size=256):
    bg = tuple(int(COLOUR.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((8, 8, size - 8, size - 8), radius=44, fill=bg + (255,))
    font = ImageFont.truetype(r'C:\Windows\Fonts\seguiemj.ttf', 136)
    glyph = Image.new('RGBA', (size * 2, size * 2), (0, 0, 0, 0))
    ImageDraw.Draw(glyph).text((size, size), EMOJI, font=font, anchor='mm', embedded_color=True)
    box = glyph.getbbox()
    if box:   # centred on what's drawn, not on the font's box
        g = glyph.crop(box)
        img.alpha_composite(g, ((size - g.width) // 2, (size - g.height) // 2))
    return img


ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
# The app's other icon files, in the same look: (file, size, fills the whole square?)
OTHERS = [('icons/icon-180.png', 180, True), ('icons/icon-192.png', 192, True), ('icons/icon-512.png', 512, True)]


def picture(size, full=False):
    """The icon at any size. full=True fills the whole square, for an iPhone or iPad Home Screen (it rounds the
    corners itself); otherwise it's the Desktop icon's rounded square, with clear corners."""
    bg = tuple(int(COLOUR.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
    if full:
        img = Image.new('RGBA', (size, size), bg + (255,))
        em = round(size * 136 / 240)
    else:
        k = size / 256
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        ImageDraw.Draw(img).rounded_rectangle((8 * k, 8 * k, size - 8 * k, size - 8 * k), radius=44 * k, fill=bg + (255,))
        em = round(136 * k)
    font = ImageFont.truetype(r'C:\Windows\Fonts\seguiemj.ttf', em)
    glyph = Image.new('RGBA', (size * 2, size * 2), (0, 0, 0, 0))
    ImageDraw.Draw(glyph).text((size, size), EMOJI, font=font, anchor='mm', embedded_color=True)
    box = glyph.getbbox()
    if box:
        g = glyph.crop(box)
        img.alpha_composite(g, ((size - g.width) // 2, (size - g.height) // 2))
    return img.convert('RGB') if full else img


if __name__ == '__main__':
    icon().save(os.path.normpath(OUT), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print('saved', os.path.normpath(OUT))
    for name, size, full in OTHERS:
        path = os.path.normpath(os.path.join(ROOT, name))
        picture(size, full).save(path)
        print('saved', path)
