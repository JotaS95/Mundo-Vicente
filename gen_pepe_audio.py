"""Genera los audios de Pepe (voz Freddie Flip de ElevenLabs) para TODOS los narradores.

Cada audio se guarda como audio/pepe/<hash>.mp3, donde <hash> se calcula sobre una
"clave" normalizada del texto (solo letras y numeros, en minusculas). script.js usa
exactamente la misma clave, asi que emojis, signos, comillas o espacios distintos ya
no rompen la busqueda del audio.
"""
import glob
import json
import os
import re
import time
import unicodedata
import urllib.request

from bs4 import BeautifulSoup

API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
VOICE_ID = "U0W3edavfdI8ibPeeteQ"  # Freddie Flip
MODEL_ID = "eleven_multilingual_v2"
OUT_DIR = os.path.join("audio", "pepe")

EMOJI_RE = re.compile(
    r"[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D\u25B6\u25BC\u23E9-\u23FA]+",
    flags=re.UNICODE,
)
LEER_RE = re.compile(r"leerTexto\(\s*(['\"`])((?:\\.|(?!\1).)*)\1", re.DOTALL)


# ---------- clave + hash (identico a script.js) ----------
def clave_pepe(texto: str) -> str:
    t = unicodedata.normalize("NFC", texto).lower()
    return "".join(ch for ch in t if ch.isalnum())


def fnv1a_64(text: str) -> str:
    h1 = 0x811C9DC5
    h2 = 0x811C9DC5
    for ch in text:
        c = ord(ch)
        h1 ^= c
        h1 = (h1 * 0x01000193) & 0xFFFFFFFF
        h2 ^= (c ^ 0x5A)
        h2 = (h2 * 0x01000193) & 0xFFFFFFFF
    return f"{h1:08x}{h2:08x}"


def nombre_archivo(texto: str) -> str:
    return fnv1a_64(clave_pepe(texto)) + ".mp3"


# ---------- texto hablado ----------
def texto_para_voz(t: str) -> str:
    t = EMOJI_RE.sub("", t)
    return re.sub(r"\s+", " ", t).strip()


def js_unescape(s: str) -> str:
    return re.sub(r"\\(.)", r"\1", s)


def texto_elemento(cont) -> str:
    """Imita leerTextoElemento() de script.js."""
    cont = BeautifulSoup(str(cont), "html.parser")
    for b in cont.select("button, .btn-hablar"):
        b.decompose()
    els = cont.select("h3, h4, p, .dato-texto, .dialogo-burbuja")
    if els:
        return "".join(e.get_text().strip() + ". " for e in els)
    return cont.get_text()


def recolectar_textos() -> list[str]:
    archivos = sorted(set(glob.glob("index.html") + glob.glob("*/index.html") + glob.glob("*/*/index.html")))
    textos, vistos = [], set()

    def add(t):
        t = texto_para_voz(t)
        k = clave_pepe(t)
        if k and k not in vistos:
            vistos.add(k)
            textos.append(t)

    for fn in archivos:
        soup = BeautifulSoup(open(fn, encoding="utf-8").read(), "html.parser")

        # 1. Botones con onclick="leerTexto('...')"
        for el in soup.select("[onclick]"):
            for m in LEER_RE.finditer(el.get("onclick", "")):
                add(js_unescape(m.group(2)))

        # 2. Botones que inyecta script.js (destacadas, datos curiosos, dialogos, acordeones)
        for h in soup.select(".destacada-info h3"):
            add(texto_elemento(h.find_parent(class_="destacada-info")))
        for h in soup.select(".dato-curioso h4"):
            add(texto_elemento(h.find_parent(class_="dato-curioso")))
        for h in soup.select(".dialogo-nombre"):
            p = h.find_parent(class_="dialogo-contenido")
            if p:
                add(texto_elemento(p))
        for c in soup.select(".acordeon-contenido"):
            add(texto_elemento(c))

        # 3. Titulos de seccion
        for t in soup.select(".seccion-titulo, .seccion-titulo-sub"):
            seccion = t.find_parent("section")
            items = seccion.select(".contador-item") if seccion else []
            if items:
                txt = "Números Increíbles. "
                for it in items:
                    num = it.select_one(".contador-numero")
                    lab = it.select_one(".contador-label")
                    if num and lab:
                        n = int(num.get("data-target", "0") or 0)
                        txt += f"{n:,}".replace(",", ".") + " " + lab.get_text().strip() + ". "
                add(txt)
            else:
                txt = t.get_text()
                sib = t.find_next_sibling()
                if sib is not None and "seccion-subtitulo" in (sib.get("class") or []):
                    txt += ". " + sib.get_text()
                add(txt)

    # 4. Frases fijas dentro de script.js
    add("¡Felicitaciones Vicente! ¡Encontraste todas las parejas! ¡Eres un campeón!")
    return textos


def tts(texto: str, destino: str) -> None:
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}",
        data=json.dumps({"text": texto, "model_id": MODEL_ID}).encode("utf-8"),
        headers={"xi-api-key": API_KEY, "Content-Type": "application/json", "Accept": "audio/mpeg"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    with open(destino, "wb") as f:
        f.write(data)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    textos = recolectar_textos()
    nuevos = [t for t in textos if not os.path.exists(os.path.join(OUT_DIR, nombre_archivo(t)))]
    print(f"Textos: {len(textos)} | ya existen: {len(textos) - len(nuevos)} | por generar: {len(nuevos)} "
          f"({sum(len(t) for t in nuevos)} caracteres)")
    errores = 0
    for i, t in enumerate(nuevos, 1):
        try:
            tts(t, os.path.join(OUT_DIR, nombre_archivo(t)))
            if i % 20 == 0:
                print(f"  {i}/{len(nuevos)}")
            time.sleep(0.15)
        except Exception as e:
            errores += 1
            print("ERROR:", t[:60], e)
    print(f"Listo. generados={len(nuevos) - errores} errores={errores}")


if __name__ == "__main__":
    main()
