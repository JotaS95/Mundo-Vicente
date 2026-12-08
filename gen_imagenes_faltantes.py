"""Genera las imagenes faltantes de Mundo de Vicente con Replicate (flux-schnell).

- Estilo: el de img/fauna/puma.png (ilustracion infantil 3D tipo pelicula animada).
- Salida: assets/imagenes/<categoria>/<archivo>.png
- Gasto: se registra cada imagen en C:/Users/silva/Desktop/Publicidad/registro_gastos.csv
  y se corta antes de pasar el tope de la corrida.
Uso:  python gen_imagenes_faltantes.py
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
COSTO_IMG = 0.003          # USD por imagen (misma tabla que generar.py)
TOPE_CORRIDA = 5.00        # USD maximo para esta corrida
DESTINO = os.path.join(BASE, "assets", "imagenes")
CARPETA = {"marinos": "oceano"}  # seccion del sitio -> subcarpeta nueva

ESTILO = (
    "children's storybook illustration in stylized 3D animated movie style, "
    "{sujeto}, centered in the foreground, full body visible, {habitat}, "
    "vibrant saturated colors, warm magical golden-hour lighting, soft glowing fireflies and sparkles, "
    "lush detailed background with gentle depth of field, whimsical and tender, highly detailed, "
    "square composition, no text, no letters, no watermark"
)
TIERNO = "an adorable cute baby {n} with big shiny expressive eyes and a sweet smile"
PLANTA = "a beautiful magical {n}, glowing softly, cute and charming"

ITEMS = {
    # ---------- AVES ----------
    "aves/halcon-peregrino.png": (TIERNO.format(n="peregrine falcon chick"), "perched on a rocky cliff ledge above the Chilean coast with ocean and sky"),
    "aves/lechuza-blanca.png": (TIERNO.format(n="barn owl"), "perched on an old wooden barn beam at twilight with a big moon"),
    "aves/loica.png": (TIERNO.format(n="long-tailed meadowlark bird with bright red chest"), "standing on a wooden fence in a green Patagonian meadow"),
    "aves/martin-pescador.png": (TIERNO.format(n="ringed kingfisher bird"), "perched on a branch over a crystal clear southern Chile river"),
    "aves/picaflor.png": (TIERNO.format(n="green-backed firecrown hummingbird"), "hovering next to red fuchsia flowers in a lush Chilean forest"),
    "aves/pinguino-magallanes.png": (TIERNO.format(n="Magellanic penguin chick"), "on a rocky Patagonian beach with cold blue sea and other penguins in the distance"),
    "aves/tordo.png": (TIERNO.format(n="glossy black austral blackbird"), "perched on a reed in a Chilean wetland"),
    "aves/tucuquere.png": (TIERNO.format(n="Magellanic horned owl"), "perched on a tree branch in a moonlit Patagonian forest"),
    "aves/turca.png": (TIERNO.format(n="moustached turca bird, brown with a cocked tail"), "standing on rocks among central Chile scrubland bushes"),
    # ---------- CARNIVORAS ----------
    "carnivoras/aldrovanda.png": (PLANTA.format(n="waterwheel carnivorous plant (Aldrovanda) floating with tiny snap traps"), "in a clear sunny pond with lily pads"),
    "carnivoras/brocchinia.png": (PLANTA.format(n="Brocchinia bromeliad carnivorous plant with tall yellow-green tube leaves"), "on a misty South American tepui plateau"),
    "carnivoras/byblis.png": (PLANTA.format(n="rainbow plant (Byblis) with thin leaves covered in shimmering sticky droplets"), "in sunny Australian sandy grassland"),
    "carnivoras/catopsis.png": (PLANTA.format(n="Catopsis bromeliad with pale powdery leaves forming a cup"), "growing on a tropical rainforest tree branch"),
    "carnivoras/cephalotus.png": (PLANTA.format(n="Albany pitcher plant (Cephalotus) with small red furry pitchers"), "in a damp mossy Australian swamp"),
    "carnivoras/drosera-capensis.png": (PLANTA.format(n="Cape sundew (Drosera capensis) with long strap leaves and red sticky tentacles"), "in a South African wetland"),
    "carnivoras/drosera.png": (PLANTA.format(n="round-leaf sundew with sparkling dew-like sticky droplets"), "in a mossy bog with morning light"),
    "carnivoras/genlisea.png": (PLANTA.format(n="corkscrew plant (Genlisea) with small purple flowers"), "in a wet sandy marsh"),
    "carnivoras/heliamphora.png": (PLANTA.format(n="sun pitcher plant (Heliamphora) with tall green and red pitchers"), "on top of a misty Venezuelan tepui mountain"),
    "carnivoras/lirio-cobra.png": (PLANTA.format(n="cobra lily (Darlingtonia) shaped like a hooded snake"), "by a cold mountain stream in a California forest"),
    "carnivoras/philcoxia.png": (PLANTA.format(n="tiny Philcoxia plant with small purple flowers and leaves hidden in white sand"), "in Brazilian sandy savanna"),
    "carnivoras/pinguicula.png": (PLANTA.format(n="butterwort (Pinguicula) rosette with glossy sticky leaves and a violet flower"), "on a wet mossy rock"),
    "carnivoras/planta-jarra.png": (PLANTA.format(n="tropical pitcher plant (Nepenthes) with big colorful hanging pitchers"), "in a lush Borneo rainforest"),
    "carnivoras/roridula.png": (PLANTA.format(n="Roridula shrub with sticky hairy leaves"), "on a sunny South African mountain slope"),
    "carnivoras/sarracenia.png": (PLANTA.format(n="trumpet pitcher plants (Sarracenia) with tall red and green veined trumpets"), "in a North American bog meadow"),
    "carnivoras/stylidium.png": (PLANTA.format(n="trigger plant (Stylidium) with delicate pink flowers"), "in Australian bushland"),
    "carnivoras/triphyophyllum.png": (PLANTA.format(n="Triphyophyllum climbing vine with sticky glandular leaves"), "in a West African tropical rainforest"),
    "carnivoras/utricularia.png": (PLANTA.format(n="bladderwort (Utricularia) with yellow flowers above water and tiny bladders below"), "in a calm sunny pond"),
    "carnivoras/venus-atrapamoscas.png": (PLANTA.format(n="Venus flytrap with open green and red toothed traps"), "in a sunny North Carolina bog"),
    "carnivoras/venus-roja.png": (PLANTA.format(n="all-red Venus flytrap with deep crimson traps"), "in a mossy bog garden"),
    # ---------- DINOSAURIOS ----------
    "dinosaurios/allosaurus.png": (TIERNO.format(n="Allosaurus dinosaur"), "in a Jurassic fern valley with volcanoes in the distance"),
    "dinosaurios/ankylosaurus.png": (TIERNO.format(n="Ankylosaurus dinosaur with armored back and club tail"), "in a Cretaceous forest clearing"),
    "dinosaurios/argentinosaurus.png": (TIERNO.format(n="Argentinosaurus long-necked dinosaur"), "on prehistoric Patagonian plains with giant conifers"),
    "dinosaurios/brachiosaurus.png": (TIERNO.format(n="Brachiosaurus long-necked dinosaur"), "eating leaves from tall prehistoric trees"),
    "dinosaurios/carnotaurus.png": (TIERNO.format(n="Carnotaurus dinosaur with two small horns"), "in a prehistoric South American plain"),
    "dinosaurios/compsognathus.png": (TIERNO.format(n="tiny Compsognathus dinosaur"), "among giant ferns on a Jurassic island"),
    "dinosaurios/diplodocus.png": (TIERNO.format(n="Diplodocus long-necked dinosaur"), "by a prehistoric lake with ferns"),
    "dinosaurios/gallimimus.png": (TIERNO.format(n="Gallimimus ostrich-like dinosaur"), "running across a prehistoric sandy plain"),
    "dinosaurios/iguanodon.png": (TIERNO.format(n="Iguanodon dinosaur with thumb spikes"), "in a lush Cretaceous forest"),
    "dinosaurios/mosasaurus.png": (TIERNO.format(n="Mosasaurus sea reptile"), "underwater in a prehistoric ocean with sun rays"),
    "dinosaurios/pachycephalosaurus.png": (TIERNO.format(n="Pachycephalosaurus dinosaur with a dome head"), "in a rocky prehistoric meadow"),
    "dinosaurios/parasaurolophus.png": (TIERNO.format(n="Parasaurolophus dinosaur with a long head crest"), "by a prehistoric river"),
    "dinosaurios/plesiosaurus.png": (TIERNO.format(n="Plesiosaurus long-necked sea reptile"), "swimming in a prehistoric turquoise sea"),
    "dinosaurios/pteranodon.png": (TIERNO.format(n="Pteranodon flying reptile"), "flying over prehistoric sea cliffs at sunset"),
    "dinosaurios/spinosaurus.png": (TIERNO.format(n="Spinosaurus dinosaur with a sail on its back"), "in a prehistoric river swamp"),
    "dinosaurios/stegosaurus.png": (TIERNO.format(n="Stegosaurus dinosaur with back plates"), "in a Jurassic fern forest"),
    "dinosaurios/t-rex.png": (TIERNO.format(n="Tyrannosaurus Rex dinosaur with tiny arms"), "in a Cretaceous jungle with a smoking volcano behind"),
    "dinosaurios/therizinosaurus.png": (TIERNO.format(n="Therizinosaurus feathered dinosaur with long claws"), "in a prehistoric forest"),
    "dinosaurios/triceratops.png": (TIERNO.format(n="Triceratops dinosaur with three horns and a frill"), "in a flowery prehistoric meadow"),
    "dinosaurios/velociraptor.png": (TIERNO.format(n="feathered Velociraptor dinosaur"), "in a prehistoric desert with red rocks"),
    # ---------- FLORA ----------
    "flora/amancay.png": (PLANTA.format(n="amancay flower (Alstroemeria aurea) with bright orange-yellow petals"), "in a Patagonian forest clearing"),
    "flora/calafate.png": (PLANTA.format(n="calafate bush with yellow flowers and purple-blue berries"), "in the windy Patagonian steppe"),
    "flora/chaura.png": (PLANTA.format(n="chaura shrub with small white and pink berries"), "in a southern Chile peat bog"),
    "flora/coiron.png": (PLANTA.format(n="golden coiron bunchgrass tussock"), "in the vast Patagonian steppe with mountains"),
    "flora/copihue.png": (PLANTA.format(n="red copihue flower, Chile's national bell-shaped flower, on a vine"), "in a lush Chilean temperate rainforest"),
    "flora/diguene.png": (PLANTA.format(n="cluster of orange round diguene fungi growing on a branch"), "on a southern beech tree in a misty Patagonian forest"),
    "flora/frutilla-silvestre.png": (PLANTA.format(n="wild Chilean strawberry plant with red berries and white flowers"), "on a mossy forest floor"),
    "flora/llareta.png": (PLANTA.format(n="llareta cushion plant like a giant green dome"), "in the high Andes mountains"),
    "flora/mata-negra.png": (PLANTA.format(n="mata negra dark green shrub"), "in the Patagonian steppe under a big sky"),
    "flora/mata-verde.png": (PLANTA.format(n="mata verde bright green shrub with small leaves"), "in Patagonian scrubland"),
    "flora/michay.png": (PLANTA.format(n="michay thorny shrub with yellow flowers and dark berries"), "at the edge of a Patagonian forest"),
    "flora/musgo-sphagnum.png": (PLANTA.format(n="soft fluffy sphagnum moss pompoms in green and red"), "in a Patagonian wetland bog"),
    "flora/mutilla.png": (PLANTA.format(n="murtilla shrub with small red berries and white bell flowers"), "in a southern Chile forest"),
    "flora/nalca.png": (PLANTA.format(n="giant nalca plant with enormous umbrella-like leaves"), "by a rainy southern Chile stream"),
    "flora/orquidea-patagonica.png": (PLANTA.format(n="small white Patagonian orchids with green dots"), "in a Patagonian meadow"),
    "flora/paramela.png": (PLANTA.format(n="paramela aromatic shrub with yellow flowers"), "on a rocky Andean slope"),
    "flora/romerillo.png": (PLANTA.format(n="romerillo shrub with thin leaves and small yellow flowers"), "in Chilean steppe hills"),
    "flora/zarzaparrilla.png": (PLANTA.format(n="zarzaparrilla currant bush with dark red berries"), "in a Patagonian forest"),
    # ---------- INSECTOS ----------
    "insectos/abeja.png": (TIERNO.format(n="honey bee"), "on a colorful flower in a sunny garden"),
    "insectos/aranita-roja.png": (TIERNO.format(n="tiny red spider"), "on a dewy spiderweb in a garden"),
    "insectos/avispa.png": (TIERNO.format(n="yellow and black wasp"), "near a paper nest on a tree branch"),
    "insectos/chinita.png": (TIERNO.format(n="red ladybug with black spots"), "on a green leaf in a garden"),
    "insectos/ciempies.png": (TIERNO.format(n="centipede with many little legs"), "on damp forest floor among leaves and mushrooms"),
    "insectos/ciervo-volante.png": (TIERNO.format(n="Chilean stag beetle (Chiasognathus) with long curved jaws"), "on a mossy log in a southern Chile forest"),
    "insectos/escarabajo-hercules.png": (TIERNO.format(n="Hercules beetle with a big horn"), "on a tree trunk in a tropical rainforest"),
    "insectos/escarabajo-pelotero.png": (TIERNO.format(n="dung beetle rolling a ball"), "on a sunny savanna path"),
    "insectos/grillo.png": (TIERNO.format(n="green cricket"), "in tall grass on a moonlit summer night"),
    "insectos/hormiga.png": (TIERNO.format(n="ant carrying a leaf"), "near an anthill in a garden"),
    "insectos/insecto-hoja.png": (TIERNO.format(n="leaf insect that looks like a green leaf"), "in a tropical rainforest"),
    "insectos/insecto-palo.png": (TIERNO.format(n="stick insect that looks like a twig"), "on a tree branch in a forest"),
    "insectos/libelula.png": (TIERNO.format(n="dragonfly with shimmering wings"), "over a pond with reeds and water lilies"),
    "insectos/luciernaga.png": (TIERNO.format(n="firefly with a glowing tail"), "in a magical forest at night"),
    "insectos/mantis.png": (TIERNO.format(n="green praying mantis"), "on a flower stem in a garden"),
    "insectos/mariposa-monarca.png": (TIERNO.format(n="monarch butterfly with orange and black wings"), "in a flower meadow"),
    "insectos/oruga.png": (TIERNO.format(n="caterpillar"), "on a leaf in a sunny garden"),
    "insectos/polilla.png": (TIERNO.format(n="fluffy moth"), "near a glowing lantern on a summer night"),
    "insectos/saltamontes.png": (TIERNO.format(n="grasshopper"), "in a sunny grassy field"),
    "insectos/tarantula.png": (TIERNO.format(n="fluffy brown Chilean tarantula"), "among rocks in dry central Chile hills"),
    # ---------- OCEANO (marinos) ----------
    "marinos/ballena-azul.png": (TIERNO.format(n="blue whale"), "swimming in the deep blue ocean with sun rays from above"),
    "marinos/caballito-mar.png": (TIERNO.format(n="seahorse"), "among colorful seaweed in a coral reef"),
    "marinos/cachalote.png": (TIERNO.format(n="sperm whale"), "in the deep blue ocean"),
    "marinos/calamar-gigante.png": (TIERNO.format(n="giant squid"), "in the deep sea with glowing bioluminescent lights"),
    "marinos/cangrejo.png": (TIERNO.format(n="red crab"), "on a sandy beach with tide pools"),
    "marinos/delfin-chileno.png": (TIERNO.format(n="Chilean dolphin, small grey dolphin with rounded fin"), "jumping in the cold blue waters of southern Chile fjords"),
    "marinos/elefante-marino.png": (TIERNO.format(n="elephant seal pup"), "on a Patagonian beach"),
    "marinos/estrella-mar.png": (TIERNO.format(n="orange starfish"), "in a colorful tide pool"),
    "marinos/foca-leopardo.png": (TIERNO.format(n="leopard seal"), "on an Antarctic ice floe with icebergs"),
    "marinos/lobo-marino.png": (TIERNO.format(n="South American sea lion pup"), "on coastal rocks of Chile with waves"),
    "marinos/mantarraya.png": (TIERNO.format(n="manta ray"), "gliding in clear blue tropical ocean"),
    "marinos/medusa.png": (TIERNO.format(n="glowing jellyfish"), "floating in the deep blue sea"),
    "marinos/narval.png": (TIERNO.format(n="narwhal with a long spiral tusk"), "in icy Arctic waters"),
    "marinos/nutria-marina.png": (TIERNO.format(n="Chilean marine otter (chungungo)"), "on rocky Chilean coastline with kelp"),
    "marinos/orca.png": (TIERNO.format(n="orca killer whale"), "jumping in a cold blue sea with mountains"),
    "marinos/pez-globo.png": (TIERNO.format(n="puffed-up pufferfish"), "in a coral reef"),
    "marinos/pez-payaso.png": (TIERNO.format(n="clownfish"), "among a sea anemone in a coral reef"),
    "marinos/pulpo.png": (TIERNO.format(n="octopus"), "on the sea floor among rocks and coral"),
    "marinos/tiburon-blanco.png": (TIERNO.format(n="friendly great white shark"), "in the open blue ocean"),
    "marinos/tortuga-marina.png": (TIERNO.format(n="sea turtle"), "swimming over a coral reef"),
    # ---------- MASCOTAS ----------
    "mascotas/alpaca.png": (TIERNO.format(n="fluffy alpaca"), "in a green Andean field with mountains"),
    "mascotas/caballo.png": (TIERNO.format(n="foal horse"), "in a green farm meadow with a wooden fence"),
    "mascotas/canario.png": (TIERNO.format(n="yellow canary bird"), "perched near a cozy sunny window with plants"),
    "mascotas/cerdito.png": (TIERNO.format(n="mini pink pig"), "in a cozy farm garden"),
    "mascotas/chinchilla.png": (TIERNO.format(n="grey fluffy chinchilla"), "on rocks in a cozy room with soft light"),
    "mascotas/cobaya.png": (TIERNO.format(n="guinea pig"), "on soft hay in a cozy home"),
    "mascotas/conejo.png": (TIERNO.format(n="bunny rabbit"), "in a garden with carrots and flowers"),
    "mascotas/erizo.png": (TIERNO.format(n="hedgehog"), "on a garden path with fallen leaves"),
    "mascotas/gallina.png": (TIERNO.format(n="chick hen"), "in a farmyard with hay"),
    "mascotas/gatito.png": (TIERNO.format(n="fluffy kitten"), "on a cozy sofa by a sunny window"),
    "mascotas/gecko.png": (TIERNO.format(n="leopard gecko"), "in a cozy terrarium with plants and rocks"),
    "mascotas/hamster.png": (TIERNO.format(n="golden hamster"), "in a cozy cage with seeds and a little house"),
    "mascotas/huron.png": (TIERNO.format(n="ferret"), "playing in a cozy living room"),
    "mascotas/iguana.png": (TIERNO.format(n="green iguana"), "on a branch in a sunny terrarium with plants"),
    "mascotas/loro.png": (TIERNO.format(n="colorful parrot"), "on a perch in a sunny tropical garden"),
    "mascotas/ninfa.png": (TIERNO.format(n="cockatiel bird with yellow crest and orange cheeks"), "on a perch near a sunny window"),
    "mascotas/pato.png": (TIERNO.format(n="mallard duckling"), "by a small farm pond"),
    "mascotas/perrito.png": (TIERNO.format(n="puppy dog"), "in a green backyard garden with a ball"),
    "mascotas/pez-dorado.png": (TIERNO.format(n="goldfish"), "in a clean round aquarium with plants"),
    "mascotas/tortuga-tierra.png": (TIERNO.format(n="tortoise"), "in a sunny garden with lettuce and flowers"),
}

# Imagenes que YA existen con otro nombre: se copian (gratis) en vez de generarse
REUTILIZAR = {
    "fauna/murcielago-orejas.png": "img/fauna/murcielago_orejas.png",
    "fauna/tuco-tuco.png": "img/fauna/tuco_tuco.png",
    "fauna/zorrillo-patagonico.png": "img/fauna/zorrillo_patagonico.png",
    "fauna/zorro-chilla.png": "img/fauna/zorro_chilla.png",
    "fauna/zorro-culpeo.png": "img/fauna/zorro_culpeo.png",
}

lock = Lock()


def leer_token():
    for linea in open(ENV_PATH, encoding="utf-8"):
        if linea.strip().startswith("REPLICATE_API_TOKEN"):
            return linea.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("ERROR: falta REPLICATE_API_TOKEN en " + ENV_PATH)


def destino_de(clave):
    seccion, archivo = clave.split("/", 1)
    return os.path.join(DESTINO, CARPETA.get(seccion, seccion), archivo)


def registrar(detalle):
    nuevo = not os.path.exists(REGISTRO_CSV)
    with lock, open(REGISTRO_CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nuevo:
            w.writerow(["fecha", "hora", "proyecto", "modelo", "costo_usd", "detalle"])
        ahora = datetime.now()
        w.writerow([ahora.strftime("%Y-%m-%d"), ahora.strftime("%H:%M:%S"), "página-vicente", MODELO, f"{COSTO_IMG:.4f}", detalle])


def generar(token, clave, sujeto, habitat):
    prompt = ESTILO.format(sujeto=sujeto, habitat=habitat)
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
            ruta = destino_de(clave)
            os.makedirs(os.path.dirname(ruta), exist_ok=True)
            with urllib.request.urlopen(url, timeout=120) as r, open(ruta, "wb") as f:
                f.write(r.read())
            registrar(f"img {clave}")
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
    token = leer_token()
    # 1. Reutilizar las que ya existen con guion bajo
    for clave, origen in REUTILIZAR.items():
        d = destino_de(clave)
        if not os.path.exists(d) and os.path.exists(os.path.join(BASE, origen)):
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(os.path.join(BASE, origen), d)
    # 2. Generar las que faltan, sin pasar el tope
    pendientes = [k for k in ITEMS if not os.path.exists(destino_de(k))]
    costo_total = len(pendientes) * COSTO_IMG
    cupo = int(TOPE_CORRIDA // COSTO_IMG)
    print(f"Pendientes: {len(pendientes)} | costo estimado: ${costo_total:.3f} USD | tope: ${TOPE_CORRIDA:.2f}")
    if len(pendientes) > cupo:
        print(f"AVISO: el lote completo cuesta ${costo_total:.2f}; se generan solo {cupo}.")
        pendientes = pendientes[:cupo]
    ok = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(generar, token, k, *ITEMS[k]): k for k in pendientes}
        for i, f in enumerate(as_completed(futs), 1):
            ok += bool(f.result())
            if i % 10 == 0:
                print(f"  {i}/{len(pendientes)} (ok={ok})")
    print(f"LISTO: generadas={ok} fallidas={len(pendientes) - ok} gasto=${ok * COSTO_IMG:.3f} USD")


if __name__ == "__main__":
    main()
