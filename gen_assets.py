# Gera texturas e modelos do item. Rode de novo se quiser ajustar cores/angulos.
import json, os
from PIL import Image, ImageDraw

RES = "src/main/resources/assets/videogameds"
for d in ("textures/item", "models/item", "lang"):
    os.makedirs(f"{RES}/{d}", exist_ok=True)

# (corpo, sombra, brilho)
COLORS = {
    "black": ((30, 30, 36), (14, 14, 18), (78, 78, 92)),
    "blue":  ((40, 96, 196), (20, 54, 124), (120, 168, 240)),
    "white": ((236, 236, 240), (186, 190, 200), (255, 255, 255)),
}

def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def shell(body, shade, light):
    img = Image.new("RGB", (128, 128), shade)
    d = ImageDraw.Draw(img)
    for y in range(56):
        d.line([(0, y), (95, y)], fill=mix(light, body, min(1, y / 22)))
    d.rectangle([0, 0, 95, 55], outline=shade)
    d.rectangle([40, 24, 55, 31], outline=mix(body, shade, .5))  # marca
    return img

def top_inner(body, shade, light):
    img = Image.new("RGB", (128, 128), shade)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 95, 55], fill=body, outline=shade)
    d.rectangle([7, 4, 88, 51], fill=(8, 8, 10))
    for y in range(7, 49):
        d.line([(12, y), (83, y)], fill=mix((190, 225, 245), (120, 175, 225), (y - 7) / 42))
    d.ellipse([46, 1, 49, 3], fill=(10, 10, 14))           # camera
    d.ellipse([3, 20, 5, 22], fill=(20, 20, 24))           # alto-falante
    d.ellipse([90, 20, 92, 22], fill=(20, 20, 24))
    return img

def bot_inner(body, shade, light):
    img = Image.new("RGB", (128, 128), shade)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 95, 55], fill=body, outline=shade)
    d.rectangle([24, 3, 71, 52], fill=(8, 8, 10))
    d.rectangle([27, 6, 68, 49], fill=(238, 241, 247))
    for i, c in enumerate([(224, 72, 72), (63, 165, 90), (240, 160, 32), (74, 123, 208)]):
        x = 29 + (i % 2) * 20; y = 9 + (i // 2) * 20
        d.rectangle([x, y, x + 17, y + 16], fill=c)
    pad = (40, 40, 48) if body[0] > 100 else (6, 6, 8)
    d.rectangle([9, 25, 19, 29], fill=pad); d.rectangle([12, 22, 16, 32], fill=pad)   # D-pad
    for (x, y) in [(82, 25), (78, 29), (86, 29), (82, 33)]:                         # ABXY
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=pad)
    d.rectangle([80, 42, 86, 43], fill=pad); d.rectangle([80, 46, 86, 47], fill=pad)  # start/select
    d.ellipse([4, 48, 6, 50], fill=(60, 220, 90))                                    # LED
    return img

for name, (b, s, l) in COLORS.items():
    shell(b, s, l).save(f"{RES}/textures/item/{name}_shell.png")
    top_inner(b, s, l).save(f"{RES}/textures/item/{name}_top.png")
    bot_inner(b, s, l).save(f"{RES}/textures/item/{name}_bot.png")

SOLID = [14, 14, 15, 15]
FULL = [0, 0, 12, 7]
# Se a tampa abrir para o lado errado no jogo, troque SIGN para -1.
SIGN = 1
# 7 quadros da animacao: (tipo, angulo)  -> 0, 22.5, 45, 67.5, 90, 112.5, 135 graus
FRAMES = [("flat", 0), ("flat", -22.5), ("flat", -45),
          ("vert", 22.5), ("vert", 0), ("vert", -22.5), ("vert", -45)]

DISPLAY = {
    "gui": {"rotation": [55, 0, 0], "translation": [0, -1, 0], "scale": [1.15, 1.15, 1.15]},
    "ground": {"rotation": [0, 0, 0], "translation": [0, 2, 0], "scale": [0.5, 0.5, 0.5]},
    "fixed": {"rotation": [90, 0, 0], "translation": [0, 0, 0], "scale": [1, 1, 1]},
    "thirdperson_righthand": {"rotation": [60, 0, 0], "translation": [0, 3, 1], "scale": [0.6, 0.6, 0.6]},
    "firstperson_righthand": {"rotation": [55, 0, 0], "translation": [0, 2, 2], "scale": [0.9, 0.9, 0.9]},
    "firstperson_lefthand": {"rotation": [55, 0, 0], "translation": [0, 2, 2], "scale": [0.9, 0.9, 0.9]},
}

def face(tex, uv): return {"uv": uv, "texture": "#" + tex}

def model(color, kind, angle):
    body = {"from": [2, 0, 4.5], "to": [14, 1, 11.5], "faces": {
        "up": face("bot", FULL), "down": face("shell", FULL),
        "north": face("shell", SOLID), "south": face("shell", SOLID),
        "east": face("shell", SOLID), "west": face("shell", SOLID)}}
    rot = {"origin": [8, 1, 4.5], "axis": "x", "angle": angle * SIGN}
    if kind == "flat":
        lid = {"from": [2, 1, 4.5], "to": [14, 2, 11.5], "faces": {
            "up": face("shell", FULL), "down": face("top", FULL),
            "north": face("shell", SOLID), "south": face("shell", SOLID),
            "east": face("shell", SOLID), "west": face("shell", SOLID)}}
    else:
        lid = {"from": [2, 1, 3.5], "to": [14, 8, 4.5], "faces": {
            "south": face("top", FULL), "north": face("shell", FULL),
            "up": face("shell", SOLID), "down": face("shell", SOLID),
            "east": face("shell", SOLID), "west": face("shell", SOLID)}}
    if angle != 0:
        lid["rotation"] = rot
    return {"textures": {
        "shell": f"videogameds:item/{color}_shell", "top": f"videogameds:item/{color}_top",
        "bot": f"videogameds:item/{color}_bot", "particle": f"videogameds:item/{color}_shell"},
        "elements": [body, lid], "display": DISPLAY}

for color in COLORS:
    for i, (kind, ang) in enumerate(FRAMES):
        m = model(color, kind, ang)
        if i == 0:
            m["overrides"] = [{"predicate": {"videogameds:anim": j}, "model": f"videogameds:item/ds_{color}_f{j}"}
                              for j in range(1, len(FRAMES))]
            path = f"{RES}/models/item/ds_{color}.json"
        else:
            path = f"{RES}/models/item/ds_{color}_f{i}.json"
        json.dump(m, open(path, "w"), indent=1)

json.dump({"item.videogameds.ds_black": "Videogame DS (Preto)", "item.videogameds.ds_blue": "Videogame DS (Azul)",
           "item.videogameds.ds_white": "Videogame DS (Branco)", "itemGroup.videogameds": "Videogame DS",
           "tooltip.videogameds.1": "Botão direito: abrir o aparelho", "tooltip.videogameds.2": "Botão direito aberto: usar",
           "tooltip.videogameds.3": "Shift + botão direito: fechar"},
          open(f"{RES}/lang/en_us.json", "w"), indent=1, ensure_ascii=False)
json.dump({"item.videogameds.ds_black": "Videogame DS (Preto)", "item.videogameds.ds_blue": "Videogame DS (Azul)",
           "item.videogameds.ds_white": "Videogame DS (Branco)", "itemGroup.videogameds": "Videogame DS",
           "tooltip.videogameds.1": "Botão direito: abrir o aparelho", "tooltip.videogameds.2": "Botão direito aberto: usar",
           "tooltip.videogameds.3": "Shift + botão direito: fechar"},
          open(f"{RES}/lang/pt_br.json", "w"), indent=1, ensure_ascii=False)
print("ok")
