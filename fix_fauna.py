import sys
with open('fauna/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_section = '''    <!-- ===== GUÍA DE FAUNA TERRESTRE DE MAGALLANES (PDF) ===== -->
    <div style="margin-top:60px;">
      <h3 style="font-family:var(--font-titulo);font-size:1.6rem;text-align:center;color:#1565c0;margin-bottom:8px;">📖 Guía de Fauna de Magallanes</h3>
      <p style="text-align:center;color:var(--color-texto-claro);margin-bottom:36px;">Más animales increíbles de nuestra región 🐦🦎</p>

      <div class="tarjeta-grid">

        <div class="tarjeta aparicion">
          <div class="tarjeta-cuerpo" style="padding-top:20px;">
            <div class="tarjeta-etiqueta" style="background:#e91e63;color:#fff;">🪿 Pato en peligro</div>
            <h3 class="tarjeta-titulo">Canquén Colorado</h3>
            <p class="tarjeta-texto">El <strong>Canquén Colorado</strong> (Chlorephaga rubidiceps) está <strong>En Peligro</strong> de extinción. Se alimenta de raíces, hojas, tallos y semillas de pastos. Tiene la cabeza y cuello pardo acanelado, patas anaranjadas y un círculo blanco alrededor de los ojos. Anida en el suelo y pone de 3 a 8 huevos.</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;padding:8px 16px;"
              onclick="leerTexto(\'El Canquén Colorado está en peligro de extinción. Se alimenta de raíces, hojas y semillas de pastos. Tiene la cabeza y cuello pardo acanelado, patas anaranjadas y un círculo blanco alrededor de los ojos. Anida en el suelo y pone de 3 a 8 huevos.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/fauna/nandu.png" alt="Ñandú patagónico"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:#795548;color:#fff;">🦤 Ave sin alas</div>
            <h3 class="tarjeta-titulo">Ñandú</h3>
            <p class="tarjeta-texto">El <strong>Ñandú</strong> (Rhea pennata) es un ave que <strong>no puede volar</strong> ¡pero corre a 70 km/h! Habita en la estepa patagónica. Tiene cuerpo robusto con plumas gris-pardas y tres dedos en cada pie. El macho hace el nido y cuida a los polluelos llamados «charitas». Pesa hasta 25 kg y mide 90-100 cm.</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto(\'El Ñandú es un ave que no puede volar pero corre a 70 kilómetros por hora. Habita en la estepa patagónica. Tiene tres dedos en cada pie. El macho hace el nido y cuida a los polluelos llamados charitas. Pesa hasta 25 kilos.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/fauna/condor.png" alt="Cóndor andino"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:#37474f;color:#fff;">🦅 El rey del cielo</div>
            <h3 class="tarjeta-titulo">Cóndor Andino</h3>
            <p class="tarjeta-texto">El <strong>Cóndor</strong> (Vultur gryphus) es el ave voladora más grande del mundo con <strong>3 metros de envergadura</strong> y hasta 15 kg. Es carroñero. El macho tiene una cresta sobre la cabeza. Pone <strong>1 huevo cada 2 años</strong> y cuida a su cría en grietas de acantilados. La madurez sexual llega entre los 8 y 10 años.</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto(\'El Cóndor Andino es el ave voladora más grande del mundo con 3 metros de envergadura. Pone un solo huevo cada 2 años y cuida a su cría en grietas de acantilados. La madurez sexual llega entre los 8 y 10 años.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/fauna/carpintero-negro.png" alt="Carpintero negro"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:#212121;color:#fff;">🪵 Ave del bosque</div>
            <h3 class="tarjeta-titulo">Carpintero Negro</h3>
            <p class="tarjeta-texto">El <strong>Carpintero Negro</strong> (Campephilus magellanicus) habita en bosques maduros. Su lengua alcanza <strong>4 veces el largo de su pico</strong> para sacar insectos de la corteza. El macho tiene cabeza y cuello rojo brillante. ¡Su golpeteo en los troncos lo delata desde lejos! Mide unos 45 cm.</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto(\'El Carpintero Negro habita en bosques maduros. Alcanza con su lengua 4 veces el largo de su pico para extraer insectos. El macho tiene la cabeza y cuello de color rojo brillante. Su golpeteo en los troncos lo delata desde lejos.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-cuerpo" style="padding-top:20px;">
            <div class="tarjeta-etiqueta" style="background:#4a148c;color:#fff;">🦉 Búho nocturno</div>
            <h3 class="tarjeta-titulo">Concón (Búho)</h3>
            <p class="tarjeta-texto">El <strong>Concón</strong> (Strix rufipes) es un búho de hábitos nocturnos en bosques maduros de Magallanes. Es carnívoro y se alimenta de roedores. Tiene cabeza grande y redonda, cuerpo voluminoso, alas anchas y cola corta. Color café oscuro con franjas claras. Pone 2 a 3 huevos entre octubre y enero.</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;padding:8px 16px;"
              onclick="leerTexto(\'El Concón es un búho nocturno que habita en bosques maduros de Magallanes. Es carnívoro y se alimenta de roedores. Tiene cabeza grande y redonda y alas anchas. Pone de 2 a 3 huevos entre octubre y enero.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-cuerpo" style="padding-top:20px;">
            <div class="tarjeta-etiqueta" style="background:#f57f17;color:#fff;">🐝 Insecto en peligro</div>
            <h3 class="tarjeta-titulo">Abejorro Patagónico</h3>
            <p class="tarjeta-texto">El <strong>Abejorro</strong> (Bombus dahlbomii) es el único abejorro nativo de Chile. ¡Está <strong>En Peligro</strong> de extinción! Cuerpo negro con pelitos naranjos. Forma colonias bajo el suelo. Habita en estepas, humedales y turberas. Se alimenta del néctar del chilco y otras flores nativas. ¡El más grande de América del Sur!</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;padding:8px 16px;"
              onclick="leerTexto(\'El Abejorro Patagónico es el único abejorro nativo de Chile y está en peligro de extinción. Cuerpo negro con pelitos naranjos. Forma colonias bajo el suelo. Es el más grande de América del Sur.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/fauna/armadillo.png" alt="Armadillo patagónico"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:#8d6e63;color:#fff;">🛡️ Armadura natural</div>
            <h3 class="tarjeta-titulo">Armadillo (Mulita)</h3>
            <p class="tarjeta-texto">El <strong>Armadillo</strong> (Chaetophractus villosus) habita en estepas patagónicas. Tiene una coraza de placas poligonales cubiertas con pelos y garras muy desarrolladas para excavar. Come insectos, invertebrados, plantas y carroña. Se reproduce en septiembre con 2 crías. Puede pesar hasta <strong>7 kg</strong> y mide 70 cm.</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto(\'El Armadillo o Mulita habita en estepas patagónicas. Tiene una coraza de placas poligonales para protegerse y garras para excavar. Come insectos, invertebrados y plantas. Puede pesar hasta 7 kilos y mide 70 centímetros.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/fauna/gato-geoffroy.png" alt="Gato de Geoffroy"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:#558b2f;color:#fff;">🐆 Gato salvaje</div>
            <h3 class="tarjeta-titulo">Gato de Geoffroy</h3>
            <p class="tarjeta-texto">El <strong>Gato de Geoffroy</strong> (Leopardus geoffroyi) habita en estepa, matorral y bosque patagónico. Es solitario y solo forma pareja durante el celo. Se alimenta de mamíferos pequeños, liebres y aves. Pesa entre 3 y 5 kg y mide alrededor de <strong>1 metro de largo</strong> incluyendo la cola. Tiene entre 1 y 3 crías.</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto(\'El Gato de Geoffroy habita en estepa y bosque patagónico. Es solitario. Se alimenta de mamíferos pequeños, liebres y aves. Pesa entre 3 y 5 kilos y mide alrededor de 1 metro de largo incluyendo la cola.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/fauna/lagartija.png" alt="Lagartija de Sarmiento"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:#00695c;color:#fff;">🦎 Reptil local</div>
            <h3 class="tarjeta-titulo">Lagartija de Sarmiento</h3>
            <p class="tarjeta-texto">La <strong>Lagartija de Sarmiento</strong> (Liolaemus sarmientoi) habita en estepa y áreas volcánicas. Es ovovivípara: <strong>incuba los huevos dentro de su vientre</strong>. Las hembras paren 2 a 7 crías en verano. En otoño-invierno entra en brumación (hibernación). Se alimenta de insectos y plantas.</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto(\'La Lagartija de Sarmiento habita en estepa y áreas volcánicas de Magallanes. Incuba los huevos dentro de su vientre. Las hembras paren 2 a 7 crías en verano. En otoño e invierno entra en brumación, que es como una hibernación.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/fauna/murcielago.png" alt="Murciélago patagónico"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:#4527a0;color:#fff;">🦇 Acróbata nocturno</div>
            <h3 class="tarjeta-titulo">Murciélago Orejas de Ratón</h3>
            <p class="tarjeta-texto">El <strong>Murciélago</strong> (Myotis chiloensis) vive en colonias en cuevas o cavidades de árboles. Habita en bosques nativos cerca de cursos de agua. Pelaje sedoso café-ocre. Las hembras paren <strong>una sola cría al año</strong> a comienzos de verano. Se alimenta de insectos como zancudos. ¡Pesa apenas 6 a 10 gramos!</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto(\'El Murciélago de Orejas de Ratón vive en colonias en cuevas o cavidades de árboles. Habita en bosques nativos de Magallanes. Las hembras paren una sola cría al año. Se alimenta de insectos como los zancudos. Pesa apenas entre 6 y 10 gramos.\', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>

      </div>
    </div>
'''

# Keep lines before 139 (index 138) and from 220 (index 219) onwards
before = lines[:138]  # lines 1-138
after = lines[219:]   # lines 220 onwards (</section> etc)

result = before + [new_section] + after
with open('fauna/index.html', 'w', encoding='utf-8') as f:
    f.writelines(result)
print('Done! Lines:', len(result))
