"""Monta a galeria da Lia Desk (capa, telas e vídeos) para o portfólio.

As imagens de origem ficam no projeto Lia Desk, pasta App (docs/imagens, com dados de mentira)
e os vídeos em docs/midia/fonte/videos (fora do git de lá). Cada tela vira um
cartão de cantos arredondados sobre um fundo escuro com brilho lilás, no formato
16:11 das miniaturas da galeria. Os vídeos saem em MP4 (H.264, sem áudio) com
um quadro parado em WebP para o poster.

    python scripts/fotos/lia-desk-galeria.py "C:/Apps/1 - Dev/Prog Soluções/2 - Meus projetos/Lia Desk/App"

Depois, rode miniaturas.py na capa (public/assets/liadesk-capa.webp).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

LIA = Path(sys.argv[1])
IMAGENS = LIA / "docs" / "imagens"
VIDEOS = LIA / "docs" / "midia" / "fonte" / "videos"
SAIDA = Path(__file__).resolve().parents[2] / "public" / "assets"

W, H = 1600, 1100  # 16:11, igual às miniaturas da galeria
CAIXA = (1440, 940)  # espaço máximo do cartão
AMPLIA_MAX = 1.5  # as capturas já são 2x; não esticar além disso
RAIO = 28


def fundo():
    """Fundo escuro com brilho lilás no alto e verde-água embaixo (cores da Lia)."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.array([11, 12, 20], np.float32)
    img = np.ones((H, W, 3), np.float32) * base

    def brilho(cx, cy, r, cor, forca):
        d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r
        a = np.clip(1 - d, 0, 1) ** 2 * forca
        return a[..., None] * (np.array(cor, np.float32) - base)

    img += brilho(W * 0.22, H * 0.05, 1100, (138, 140, 255), 0.30)
    img += brilho(W * 0.85, H * 0.15, 900, (150, 70, 190), 0.18)
    img += brilho(W * 0.55, H * 1.05, 1000, (0, 150, 140), 0.20)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")


def tamanho(w, h):
    k = min(CAIXA[0] / w, CAIXA[1] / h, AMPLIA_MAX)
    return round(w * k), round(h * k)


def mascara(w, h):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), RAIO, fill=255)
    return m


def posicao(w, h):
    return (W - w) // 2, (H - h) // 2


def fundo_com_sombra(w, h):
    bg = fundo().convert("RGBA")
    x, y = posicao(w, h)
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle((x, y + 26, x + w, y + h + 26), RAIO, fill=(0, 0, 0, 150))
    return Image.alpha_composite(bg, sombra.filter(ImageFilter.GaussianBlur(34)))


def borda(w, h):
    b = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x, y = posicao(w, h)
    ImageDraw.Draw(b).rounded_rectangle((x, y, x + w - 1, y + h - 1), RAIO, outline=(255, 255, 255, 34), width=2)
    return b


def cortar_vazio(im, margem=56):
    """Corta o papel de parede que sobra em volta do painel preto da ilha."""
    a = np.asarray(im.convert("RGB")).astype(int)
    preto = a.sum(axis=2) < 12
    linhas = np.where(preto.sum(axis=1) > 40)[0]
    colunas = np.where(preto.sum(axis=0) > 40)[0]
    if not len(linhas):
        return im
    caixa = (
        max(colunas[0] - margem, 0),
        max(linhas[0] - margem, 0),
        min(colunas[-1] + margem, im.width),
        min(linhas[-1] + margem, im.height),
    )
    return im.crop(caixa)


def quadro(im, nome):
    im = im.convert("RGB")
    w, h = tamanho(*im.size)
    tela = im.resize((w, h), Image.LANCZOS)
    out = fundo_com_sombra(w, h)
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    camada.paste(tela.convert("RGBA"), posicao(w, h), mascara(w, h))
    out = Image.alpha_composite(out, camada)
    out = Image.alpha_composite(out, borda(w, h)).convert("RGB")
    destino = SAIDA / f"liadesk-{nome}.webp"
    out.save(destino, "WEBP", quality=84, method=6)
    print(f"{destino.name}: {destino.stat().st_size // 1024} KB")


def duracao(arquivo):
    return subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arquivo),
    ], text=True).strip()


def video(origem, nome, recorte=None):
    """Põe o vídeo no mesmo cartão, em MP4 sem áudio, e grava o poster em WebP."""
    ow, oh = map(int, subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height", "-of", "csv=p=0", str(origem),
    ], text=True).strip().split(","))
    if recorte:
        ow, oh = recorte[2], recorte[3]
    w, h = tamanho(ow, oh)
    w, h = w - w % 2, h - h % 2
    x, y = posicao(w, h)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        fundo_com_sombra(w, h).convert("RGB").save(tmp / "fundo.png")
        mascara(w, h).save(tmp / "mascara.png")
        borda(w, h).save(tmp / "borda.png")
        corte = f"crop={recorte[2]}:{recorte[3]}:{recorte[0]}:{recorte[1]}," if recorte else ""
        filtro = (
            f"[1:v]{corte}scale={w}:{h}:flags=lanczos,format=rgba[v];"
            f"[2:v]format=gray[m];[v][m]alphamerge[va];"
            f"[0:v][va]overlay={x}:{y}:shortest=1[o];[o][3:v]overlay=0:0:shortest=1,format=yuv420p"
        )
        destino = SAIDA / f"liadesk-{nome}.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-loop", "1", "-i", str(tmp / "fundo.png"),
            "-i", str(origem),
            "-loop", "1", "-i", str(tmp / "mascara.png"),
            "-loop", "1", "-i", str(tmp / "borda.png"),
            "-filter_complex", filtro,
            "-t", duracao(origem), "-an", "-r", "30", "-c:v", "libx264", "-preset", "slow", "-crf", "27",
            "-movflags", "+faststart", str(destino),
        ], check=True)
        poster = SAIDA / f"liadesk-{nome}.webp"
        dur = float(duracao(destino))
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{dur * 0.6:.2f}", "-i", str(destino),
            "-frames:v", "1", "-c:v", "libwebp", "-quality", "82", str(poster),
        ], check=True)
    print(f"{destino.name}: {destino.stat().st_size // 1024} KB (+ poster {poster.stat().st_size // 1024} KB)")


def capa():
    """Recorte 16:10 do banner (ilha + nome + slogan) para o cartão do projeto."""
    b = Image.open(IMAGENS / "banner.jpg").convert("RGB")
    w = round(b.height * 16 / 10)
    x = (b.width - w) // 2
    destino = SAIDA / "liadesk-capa.webp"
    b.crop((x, 0, x + w, b.height)).save(destino, "WEBP", quality=86, method=6)
    print(f"{destino.name}: {destino.stat().st_size // 1024} KB")


def estante_sem_abas():
    """As abas da estante têm nomes reais de trabalho; ficam cobertas pelo fundo do painel."""
    im = Image.open(IMAGENS / "estante.png").convert("RGB")
    ImageDraw.Draw(im).rectangle((820, 88, 1046, 154), fill=(0, 0, 0))
    return im


if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    capa()
    for n in ["ilha-entalhe", "notificacoes", "permissao"]:
        quadro(cortar_vazio(Image.open(IMAGENS / f"{n}.png")), n)
    # O painel fica translúcido embaixo: nesses dois o corte é manual.
    quadro(Image.open(IMAGENS / "musica-letra.png").crop((120, 0, 1400, 700)), "musica-letra")
    quadro(estante_sem_abas().crop((280, 0, 1240, 670)), "estante")
    quadro(Image.open(IMAGENS / "painel-de-mesa.png"), "painel-de-mesa")
    quadro(Image.open(IMAGENS / "bolinha.png"), "bolinha")
    for n in ["mapa-mental", "central-reunioes", "central-saude", "central-estudio"]:
        quadro(Image.open(IMAGENS / f"{n}.png"), n)
    for n in ["conversa", "pronta-agua", "controle-visual", "pixel-art", "dinamismo"]:
        video(VIDEOS / f"{n}.mp4", n)
