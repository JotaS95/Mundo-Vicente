"""Regenera las 127 imagenes de assets/imagenes/ en estilo fotografia realista / paleo-arte realista.

- Conserva intactas img/ y las 5 imagenes reutilizadas de assets/imagenes/fauna/.
- Hace respaldo previo en assets/imagenes_backup_caricatura/ sin borrar archivos.
- Registra cada gasto en C:/Users/silva/Desktop/Publicidad/registro_gastos.csv respetando el tope de $5.00 USD.
"""
import csv
import json
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from threading import Lock

BASE = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = r"C:\Users\silva\Desktop\Publicidad\.env"
REGISTRO_CSV = r"C:\Users\silva\Desktop\Publicidad\registro_gastos.csv"
MODELO = "black-forest-labs/flux-schnell"
COSTO_IMG = 0.003
TOPE_TOTAL_USD = 5.00
DESTINO = os.path.join(BASE, "assets", "imagenes")
BACKUP = os.path.join(BASE, "assets", "imagenes_backup_caricatura")
CARPETA = {"marinos": "oceano"}

import gen_imagenes_faltantes as base_mod

lock = Lock()

ESTILO_FAUNA = (
    "Authentic documentary wildlife photograph of a real adult {especie}, {habitat}, "
    "natural daylight, crisp authentic fur, feathers, scales or chitin textures, realistic anatomy and natural eyes, "
    "shot on 200mm telephoto lens, shallow depth of field, clean full-bleed photo, "
    "square composition, no cartoon, no 3D render, no cute big eyes, no smiling face, no text, no logo, no watermark"
)
ESTILO_PLANTA = (
    "Authentic botanical nature photograph of a real {especie}, {habitat}, "
    "natural sunlight, crisp authentic plant leaves and textures, documentary macro photography, clean full-bleed photo, "
    "square composition, no cartoon, no 3D render, no illustration, no text, no logo, no watermark"
)
ESTILO_DINO = (
    "Museum-quality scientific paleoart realistic scene of an adult {especie}, {habitat}, "
    "accurate prehistoric anatomy, realistic skin, scales or feathers, natural daylight, documentary realism, "
    "square composition, no cartoon, no cute big eyes, no smiling face, no text, no logo, no watermark"
)


def limpiar_sujeto(sujeto: str) -> str:
    # Quita el envoltorio caricaturesco "an adorable cute baby ... with big shiny expressive eyes and a sweet smile"
    s = re.sub(r"^an adorable cute baby\s+", "", sujeto)
    s = re.sub(r"\s+with big shiny expressive eyes and a sweet smile$", "", s)
    s = re.sub(r"^a beautiful magical\s+", "", s)
    s = re.sub(r",\s*glowing softly,\s*cute and charming$", "", s)
    # Quita palabras que inducen caricatura o apariencia de bebe
    for w in ("friendly ", "fluffy ", " chick", " pup"):
        s = s.replace(w, "")
    return s.strip()


def armar_prompt(clave: str, sujeto: str, habitat: str) -> str:
    sec = clave.split("/", 1)[0]
    especie = limpiar_sujeto(sujeto)
    if sec == "dinosaurios":
        return ESTILO_DINO.format(especie=especie, habitat=habitat)
    if sec in ("carnivoras", "flora"):
        return ESTILO_PLANTA.format(especie=especie, habitat=habitat)
    return ESTILO_FAUNA.format(especie=especie, habitat=habitat)


def destino_de(clave: str) -> str:
    seccion, archivo = clave.split("/", 1)
    return os.path.join(DESTINO, CARPETA.get(seccion, seccion), archivo)


def respaldo_de(clave: str) -> str:
    seccion, archivo = clave.split("/", 1)
    return os.path.join(BACKUP, CARPETA.get(seccion, seccion), archivo)


def gasto_acumulado() -> float:
    if not os.path.exists(REGISTRO_CSV):
        return 0.0
    total = 0.0
    with open(REGISTRO_CSV, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                total += float(row.get("costo_usd", 0))
            except ValueError:
                pass
    return total


def registrar(detalle: str):
    nuevo = not os.path.exists(REGISTRO_CSV)
    with lock, open(REGISTRO_CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nuevo:
            w.writerow(["fecha", "hora", "proyecto", "modelo", "costo_usd", "detalle"])
        ahora = datetime.now()
        w.writerow([ahora.strftime("%Y-%m-%d"), ahora.strftime("%H:%M:%S"), "página-vicente", MODELO, f"{COSTO_IMG:.4f}", detalle])


def generar_realista(token: str, clave: str, sujeto: str, habitat: str) -> bool:
    ruta = destino_de(clave)
    bkp = respaldo_de(clave)
    if os.path.exists(ruta) and not os.path.exists(bkp):
        os.makedirs(os.path.dirname(bkp), exist_ok=True)
        shutil.copy2(ruta, bkp)

    prompt = armar_prompt(clave, sujeto, habitat)
    body = json.dumps({"input": {"prompt": prompt, "aspect_ratio": "1:1", "output_format": "png",
                                 "num_outputs": 1, "go_fast": True, "megapixels": "1"}}).encode()
    for intento in range(6):
        req = urllib.request.Request(
            f"https://api.replicate.com/v1/models/{MODELO}/predictions", data=body,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "Prefer": "wait"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                pred = json.load(r)
            while pred.get("status") not in ("succeeded", "failed", "canceled"):
                time.sleep(1.5)
                g = urllib.request.Request(pred["urls"]["get"], headers={"Authorization": f"Bearer {token}"})
                with urllib.request.urlopen(g, timeout=60) as r:
                    pred = json.load(r)
            if pred["status"] != "succeeded":
                raise RuntimeError(pred.get("error"))
            url = pred["output"][0] if isinstance(pred["output"], list) else pred["output"]
            os.makedirs(os.path.dirname(ruta), exist_ok=True)
            with urllib.request.urlopen(url, timeout=120) as r, open(ruta, "wb") as f:
                f.write(r.read())
            registrar(f"realista {clave}")
            return True
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(10 * (intento + 1))
                continue
            print("ERROR", clave, e.code, e.read()[:200])
            return False
        except Exception as e:
            print("ERROR", clave, e)
            time.sleep(3)
    return False


def main():
    token = base_mod.leer_token()
    items = list(base_mod.ITEMS.items())
    # Filtrar por categoria si se pasan argumentos (ej: python gen_imagenes_realistas.py aves carnivoras)
    cats = set(sys.argv[1:])
    if cats:
        items = [(k, v) for k, v in items if k.split("/", 1)[0] in cats or CARPETA.get(k.split("/", 1)[0]) in cats]

    gastado = gasto_acumulado()
    disponible = max(0.0, TOPE_TOTAL_USD - gastado)
    cupo = int(disponible // COSTO_IMG)
    costo_lote = len(items) * COSTO_IMG
    print(f"Lote: {len(items)} imgs (${costo_lote:.3f} USD) | Gastado CSV: ${gastado:.3f} | Disponible: ${disponible:.3f} (cupo {cupo})")
    if len(items) > cupo:
        print(f"AVISO: se recorta el lote a {cupo} para no superar ${TOPE_TOTAL_USD:.2f} USD.")
        items = items[:cupo]

    ok = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(generar_realista, token, k, v[0], v[1]): k for k, v in items}
        for i, f in enumerate(as_completed(futs), 1):
            ok += bool(f.result())
            if i % 10 == 0 or i == len(items):
                print(f"  {i}/{len(items)} (ok={ok})")
    print(f"LISTO: ok={ok} fallidas={len(items) - ok} gasto_lote=${ok * COSTO_IMG:.3f} USD | total_csv=${gasto_acumulado():.3f} USD")


if __name__ == "__main__":
    main()
