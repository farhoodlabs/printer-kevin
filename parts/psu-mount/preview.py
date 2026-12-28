"""Render the current public build. Usage: preview.py BUILD preview.png (Pillow >= 10.1)."""
from pathlib import Path
import sys
import trimesh
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from render import view, BLACK

YEL = (242/255, 196/255, 13/255)  # SolidCraft #f2c40d

build = Path(sys.argv[1])
bg = (247, 248, 249)
sheet = Image.new('RGB', (1440, 1010), (29, 34, 41))
draw = ImageDraw.Draw(sheet)


def label(x, y, text, size, color):
    draw.text((x, y), text, font=ImageFont.load_default(size=size), fill=color)


def tile(index, title, note, items, angle):
    x = 14 + (index % 3)*476
    y = 94 + (index // 3)*456
    img = Image.fromarray(view(items, *angle, px=830, bg=bg))
    draw.rectangle([x, y, x+459, y+439], fill=bg)
    sheet.paste(img.resize((365, 365), Image.Resampling.LANCZOS), (x+47, y+62))
    label(x+18, y+12, title, 22, (31, 36, 42))
    label(x+18, y+39, note, 17, (76, 85, 94))


def part(name, color, shift=(0, 0, 0)):
    return trimesh.load(build / f'{name}.stl').apply_translation(shift), color


label(28, 24, 'KEVIN   /   UHP-350', 35, '#ffcf19')
label(379, 32, 'PSU mount     /     Assembly and print orientations', 24, 'white')
label(1090, 32, 'HOLD   /   DO NOT PRINT', 24, '#ffcf19')
cap = part('assembled-front-cap', YEL)
bracket = part('assembled-bracket-front', BLACK)
tile(0, 'Matching endcaps', '18 mm clear between cap and Y idler',
     [part('ref-idler', YEL), cap, bracket], (12, 108))
tile(1, 'Terminal access', 'Move the whole cap forward 25 mm',
     [part('assembled-front-cap', YEL, (0, 25, 0)), bracket,
      part('ref-psu', (0.45, 0.48, 0.52))], (22, 147))
tile(2, 'Reinforced brackets', 'Both bed faces with 4 x 4 mm braces',
     [part('kevin-psu-bracket-front', BLACK),
      part('kevin-psu-bracket-rear', BLACK, (57, 0, 0))], (-68, -100))
tile(3, 'Front cap', 'Front face on the bed, cavity up',
     [part('kevin-psu-front-cap', YEL)], (42, -55))
tile(4, 'Full-width rear face', 'Centred inlet   /   41 mm screw spacing',
     [part('assembled-rear-cap', YEL), part('assembled-iec-panel', YEL)], (24, -125))
tile(5, 'Rear parts on the bed', '71 mm shell   /   6 mm with lips',
     [part('kevin-psu-rear-cap', YEL), part('kevin-psu-iec-panel', YEL, (64, 0, 0))], (55, -105))
sheet.save(sys.argv[2])
