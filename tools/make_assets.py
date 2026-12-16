#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (820x460) com PIL a partir da
saída REAL de `./bin/ara966 demo`. Cena: gravador de campo com carretéis
e microfone parabólico na mata, espectrograma em papel ao lado.
Simulação rotulada, como no resto do agente."""
import math
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
L, A = 820, 460
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = lambda t: ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", t)  # noqa: E731
SERIF_I = lambda t: ImageFont.truetype(FD + "DejaVuSerif.ttf", t)  # noqa: E731
MONO = lambda t: ImageFont.truetype(FD + "DejaVuSansMono.ttf", t)  # noqa: E731


def ler_demo():
    saida = subprocess.run([str(RAIZ / "bin" / "ara966"), "demo"],
                           capture_output=True, text=True, check=True, cwd=RAIZ).stdout
    dados = {}
    for chave in ("plantados", "deteccoes", "acertos", "precisao", "revocacao"):
        m = re.search(rf"^{chave}: ([\d.]+)", saida, re.M)
        if not m:
            sys.exit(f"demo inesperada: sem {chave}")
        dados[chave] = float(m.group(1))
    return dados


def cena(d, giro=0.0, varredura=1.0):
    img = Image.new("RGB", (L, A), (36, 56, 42))
    dr = ImageDraw.Draw(img, "RGBA")
    for x in range(0, L, 46):  # troncos da mata
        dr.rectangle([x, 0, x + 20, A], fill=(31, 49, 36))
    dr.text((30, 18), "ARA 966 · Bioacústica", font=SERIF_B(27), fill=(239, 230, 205))
    dr.text((30, 52), "gravador de campo na mata — simulação rotulada, espécies fictícias",
            font=SERIF_I(14), fill=(201, 212, 174))
    # copa e parábola
    for cx, cy, r, cor in [(70, 120, 46, (70, 96, 60)), (150, 100, 38, (82, 112, 74)),
                            (330, 108, 42, (60, 86, 54))]:
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cor)
    dr.pieslice([96, 96, 300, 300], 180, 330, fill=(216, 207, 178), outline=(138, 107, 66), width=4)
    dr.line([198, 198, 248, 148], fill=(67, 48, 31), width=6)
    dr.ellipse([240, 140, 258, 158], fill=(43, 33, 24))
    dr.rectangle([192, 196, 204, 300], fill=(67, 48, 31))
    for i in range(3):  # ondas chegando
        r = 26 + i * 20 + giro * 8
        dr.arc([300 - r, 96 - r // 2, 300 + r, 96 + r // 2], 300, 40,
               fill=(217, 154, 61), width=3)
    # gravador com carretéis
    dr.rounded_rectangle([52, 296, 356, 432], 14, fill=(93, 70, 48), outline=(44, 31, 19), width=3)
    dr.rounded_rectangle([74, 310, 334, 338], 4, fill=(233, 223, 196))
    dr.text((204, 316), "GRAVADOR DE CAMPO · FITA 966", font=MONO(12), fill=(67, 48, 31), anchor="ma")
    for cx in (128, 280):
        dr.ellipse([cx - 42, 346, cx + 42, 430], fill=(36, 26, 16), outline=(138, 107, 66), width=5)
        for k in range(6):
            ang = giro * 2 * math.pi + k * math.pi / 3
            dr.ellipse([cx + 26 * math.cos(ang) - 7, 388 + 26 * math.sin(ang) - 7,
                        cx + 26 * math.cos(ang) + 7, 388 + 26 * math.sin(ang) + 7],
                       fill=(200, 168, 105))
        dr.ellipse([cx - 11, 377, cx + 11, 399], fill=(233, 223, 196))
    dr.ellipse([188, 380, 220, 412], fill=(179, 84, 46), outline=(124, 53, 25), width=3)
    # papel do espectrograma
    dr.rounded_rectangle([392, 92, 792, 432], 6, fill=(243, 236, 217))
    dr.text((412, 106), "Espectrograma tempo × frequência", font=SERIF_B(17), fill=(46, 70, 48))
    bandas, dur = 7, 60
    gx, gy, gw, gh = 440, 140, 330, 196
    cw, ch = gw / dur, gh / bandas
    for b in range(bandas):
        for t in range(dur):
            v = 0.16 + 0.1 * math.sin(t / 5 + b * 2.1) ** 2
            if (t * 7 + b * 13) % 29 == 0:
                v = 0.92
            cor = (int(232 - 180 * v), int(220 - 130 * v), int(178 - 130 * v))
            if t / dur <= varredura:
                dr.rectangle([gx + t * cw, gy + b * ch, gx + (t + 1) * cw, gy + (b + 1) * ch - 1],
                             fill=cor)
    dr.line([gx + gw * varredura, gy, gx + gw * varredura, gy + gh], fill=(140, 47, 27), width=3)
    dr.text((412, 348), f"plantados {d['plantados']:.0f} · detecções {d['deteccoes']:.0f} · "
                        f"acertos {d['acertos']:.0f}", font=MONO(14), fill=(67, 48, 31))
    dr.text((412, 374), f"precisão {d['precisao']:.2f} · revocação {d['revocacao']:.2f}",
            font=MONO(14), fill=(67, 48, 31))
    dr.text((412, 402), "espécies fictícias · detector de limiar de brinquedo",
            font=SERIF_I(13), fill=(107, 90, 62))
    return img


def main():
    d = ler_demo()
    cena(d, giro=0.35).save(RAIZ / "assets" / "print.png")
    quadros = [cena(d, giro=i / 12, varredura=(i + 1) / 12) for i in range(12)]
    quadros += [cena(d, giro=1.0)] * 4
    quadros[0].save(RAIZ / "assets" / "demo.gif", save_all=True,
                    append_images=quadros[1:], duration=140, loop=0)
    print("assets/print.png e assets/demo.gif gerados (820x460)")


if __name__ == "__main__":
    main()
