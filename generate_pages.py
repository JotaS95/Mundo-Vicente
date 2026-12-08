import os

html_header = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Mundo de Vicente - {title}</title>
  <link rel="stylesheet" href="../style.css">
</head>
<body>

<header class="header-principal">
  <div class="logo">🌟 Mundo de Vicente</div>
  <nav class="nav-principal">
    <a href="../index.html">Inicio</a>
    <a href="../dinosaurios/index.html">Dinosaurios</a>
    <a href="../fauna/index.html">Fauna Magallánica</a>
    <a href="../aves/index.html">Aves</a>
    <a href="../flora/index.html">Flora</a>
    <a href="../marinos/index.html">Marinos</a>
    <a href="../mascotas/index.html">Mascotas</a>
    <a href="../juegos/index.html">Juegos</a>
  </nav>
</header>

<section class="hero-seccion" style="background: linear-gradient(135deg, {color1} 0%, {color2} 100%);">
  <div class="hero-contenido">
    <h1 class="hero-titulo">{hero_title}</h1>
    <p class="hero-subtitulo">{hero_sub}</p>
    <button class="btn-narrador" onclick="leerTexto('{narrador}', this)">
      <span class="icono-voz">🔊</span> Escuchar
    </button>
  </div>
  <svg class="hero-onda" viewBox="0 0 1440 120" preserveAspectRatio="none">
    <path fill="#ffffff" d="M0,60 C320,120 420,0 740,60 C1060,120 1120,0 1440,60 L1440,120 L0,120 Z"></path>
  </svg>
</section>

<section class="contenido-principal">
  <div class="contenedor">
    <div style="margin-top:60px;">
      <div class="tarjeta-grid">
"""

html_footer = """
      </div>
    </div>
  </div>
</section>

<footer class="footer">
  <svg class="footer-onda" viewBox="0 0 1440 60" preserveAspectRatio="none">
    <path fill="#FF7043" d="M0,30 C240,60 480,0 720,30 C960,60 1200,0 1440,30 L1440,0 L0,0 Z"></path>
  </svg>
  <div class="footer-contenido">
    <button class="btn-narrador-footer" 
      onclick="leerTexto('Hecho con mucho amor de papá para Vicente. Sigue explorando, aprendiendo y descubriendo el mundo. Pepe y tú son el mejor equipo de exploradores hijo. Te amo mucho chancho.', this)" title="Escuchar mensaje">
      <span class="icono-voz">🔊</span> Escuchar Mensaje
    </button>
    <h3>🌟 Hecho con mucho amor de papá para Vicente 🌟</h3>
    <p>🌎Sigue explorando, aprendiendo y descubriendo el mundo 🌎</p>
    <p style="margin-top:15px; opacity:0.6;">🐻💛Pepe y tú son el mejor equipo de exploradores hijo 🐻💛<br>🐻💛Te amo mucho chancho🐻💛</p>
    <img src="../img/general/png-pepe.png" alt="Pepe" class="footer-pepe">
  </div>
</footer>

<div class="pepe-guia" id="pepeGuia">
  <div class="pepe-tooltip" id="pepeTooltip">¡Haz clic en las secciones para aprender cosas nuevas! 🌟</div>
  <img src="../img/general/png-pepe.png" alt="Pepe guía">
</div>

<div class="control-narrador" id="controlNarrador">
  <button id="btnPausarNarrador" onclick="togglePausarNarrador()" title="Pausar/Continuar lectura">⏸️</button>
  <button id="btnDetenerNarrador" onclick="detenerNarrador()" title="Detener la lectura">⏹️</button>
</div>

<button class="btn-subir" id="btnSubir" onclick="subirArriba()" title="Volver al inicio">⬆️</button>

<script src="../script.js"></script>
</body>
</html>
"""

def create_card(name, category, desc, tag_color, folder):
    desc_clean = desc.replace("'", "\\'").replace('"', '')
    img_name = name.lower().replace(' ', '-').replace('á','a').replace('é','e').replace('í','i').replace('ó','o').replace('ú','u').replace('ñ','n')
    return f"""
        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/{folder}/{img_name}.png" alt="{name}"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:{tag_color};color:#fff;">{category}</div>
            <h3 class="tarjeta-titulo">{name}</h3>
            <p class="tarjeta-texto">{desc}</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto('{name}. {desc_clean}', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>
"""

# 1. AVES
os.makedirs('aves', exist_ok=True)
aves_data = [
    ('Águila Chilena', '🦅 Cazadora rapaz', 'Es una de las aves rapaces más grandes de Chile. Caza roedores y serpientes desde el cielo con su increíble visión.'),
    ('Cachudito', '🐦 Pajarito pequeño', 'Un pajarito muy inquieto y pequeño que tiene un copete o cuernitos de plumas en su cabeza.'),
    ('Carpinterito', '🪵 Carpintero menor', 'El pájaro carpintero más pequeño. Trepa los troncos buscando insectos debajo de la corteza de los árboles.'),
    ('Cernícalo', '🦅 Rapaz veloz', 'Un pequeño halcón muy rápido que puede quedarse flotando en el aire mientras busca a su presa en el suelo.'),
    ('Chercán', '🐦 Cantarín', 'Un ave pequeñita de color café que canta muy fuerte. Siempre levanta su colita cuando está posado.'),
    ('Chincol', '🐦 Ave con collar', 'Muy común en los campos y jardines. El macho tiene un hermoso collar de color canela en el cuello.'),
    ('Chuncho', '🦉 Búho diurno', 'Un búho muy pequeño que también sale de día. Es un gran cazador a pesar de su tamaño diminuto.'),
    ('Diuquita', '🐦 Gris y blanca', 'Un pájaro gris y blanco muy amigable que anda en bandadas. Su canto anuncia el amanecer.'),
    ('Halcón Peregrino', '⚡ El más rápido', '¡El animal más rápido del planeta! Cuando cae en picada para cazar puede alcanzar los 300 kilómetros por hora.'),
    ('Lechuza Blanca', '🦉 Ave nocturna', 'Tiene la cara en forma de corazón y plumas blancas. Vuela sin hacer nada de ruido para cazar ratones de noche.'),
    ('Loica', '❤️ Pecho rojo', 'Se reconoce por su hermoso pecho rojo intenso. Vive en campos abiertos y hace su nido en el suelo.'),
    ('Picaflor', '🌺 Vuelo mágico', 'Vuela tan rápido que sus alas zumban. Puede volar hacia atrás y se alimenta del néctar de las flores.'),
    ('Tordo', '🖤 Pájaro negro', 'Es de color negro brillante. Le encanta caminar por el pasto buscando insectos y se junta en grupos muy grandes.'),
    ('Tucúquere', '🦉 El gran búho', 'Es el búho más grande de Chile. Tiene plumas en la cabeza que parecen cuernos o grandes orejas.'),
    ('Turca', '🦃 Caminadora', 'Una de las aves más típicas. Casi no vuela, prefiere correr rápidamente por el suelo y esconderse en los matorrales.')
]
aves_html = html_header.format(
    title='Aves', color1='#4fc3f7', color2='#0288d1',
    hero_title='¡Las Aves Voladoras!', hero_sub='Descubre los pájaros más increíbles',
    narrador='Bienvenido a la sección de Aves. ¡Aquí conocerás pájaros fantásticos, desde pequeños picaflores hasta águilas gigantes!'
)
for a in aves_data: aves_html += create_card(a[0], a[1], a[2], '#0288d1', 'fauna')
aves_html += html_footer
with open('aves/index.html', 'w', encoding='utf-8') as f: f.write(aves_html)

# 2. FLORA
os.makedirs('flora', exist_ok=True)
flora_data = [
    ('Chilco', '🌺 Flor de la Patagonia', 'Un arbusto que tiene hermosas flores colgantes en forma de campanitas de color fucsia y morado. ¡A los picaflores les encanta!'),
    ('Calafate', '🫐 Fruto dulce', 'Un arbusto con espinas que da un pequeño fruto oscuro muy dulce. Cuenta la leyenda que el que come Calafate, siempre vuelve a la Patagonia.'),
    ('Nalca', '🌿 Hoja gigante', '¡Tiene unas hojas enormes que pueden medir más de 1 metro! Crece en lugares húmedos y su tallo se puede comer como ensalada.'),
    ('Lenga', '🌳 Árbol majestuoso', 'Un gran árbol de los bosques del sur. En otoño, sus hojas se vuelven de color rojo y anaranjado brillante, ¡es un espectáculo hermoso!'),
    ('Notro', '🌸 Árbol de fuego', 'Un pequeño árbol que en primavera se llena de muchísimas flores rojas alargadas que parecen fuego rojo intenso.'),
    ('Ñirre', '🌳 Árbol patagónico', 'Crece en zonas frías y ventosas de la Patagonia. Sus hojas tienen un borde rizado parecido a pequeños dientes.'),
    ('Orquídea Porcelana', '💮 Flor elegante', 'Una hermosa flor blanca con bordes verdes que parece estar hecha de porcelana fina. Crece en el suelo patagónico.'),
    ('Digüeñe', '🍄 Hongo del árbol', 'Es un hongo redondo y naranjo que crece en los troncos de los árboles en primavera. ¡Parece una pelotita de golf anaranjada y es comestible!'),
    ('Morchela', '🍄 Hongo esponja', 'Un hongo muy raro que tiene forma de panal de abejas o de esponja alargada. Crece en los bosques y es muy buscado para cocinar.'),
    ('Zapatito de la Virgen', '🌼 Flor curiosa', 'Una pequeña flor amarilla muy brillante que, si la miras bien, ¡tiene la forma de un zapatito o de un guante!')
]
flora_html = html_header.format(
    title='Flora', color1='#aed581', color2='#558b2f',
    hero_title='¡Naturaleza y Flora!', hero_sub='Árboles, flores y hongos maravillosos',
    narrador='Bienvenido a la Flora. Aquí descubriremos flores increíbles, árboles gigantes y hongos misteriosos que crecen en los bosques.'
)
for a in flora_data: flora_html += create_card(a[0], a[1], a[2], '#558b2f', 'flora')
flora_html += html_footer
with open('flora/index.html', 'w', encoding='utf-8') as f: f.write(flora_html)

# 3. DINOSAURIOS
os.makedirs('dinosaurios', exist_ok=True)
dinos_data = [
    ('Tiranosaurio Rex', '🦖 El Rey Lagarto', '¡El carnívoro más temible de todos! Tenía dientes del tamaño de una banana, mandíbulas súper fuertes y unos bracitos muy cortos. Era el rey indiscutido de su época.'),
    ('Triceratops', '🦏 Tres Cuernos', 'Un dinosaurio herbívoro gigante con tres grandes cuernos en su cara y un collar de hueso detrás de su cabeza que usaba como escudo para defenderse.'),
    ('Velociraptor', '🏃 Corredor veloz', 'Un dinosaurio pequeño pero extremadamente rápido e inteligente. Cazaban en grupo y tenían una gran garra en forma de hoz en cada pie.'),
    ('Brachiosaurus', '🦒 Cuello Largo', '¡Uno de los dinosaurios más altos! Su cuello larguísimo le permitía alcanzar las hojas más altas de los árboles. Pesaba tanto como 10 elefantes juntos.'),
    ('Estegosaurio', '🛡️ Espalda con placas', 'Caminaba en cuatro patas y tenía enormes placas de hueso en toda su espalda. En la punta de su cola tenía 4 picos largos para defenderse.'),
    ('Pterodáctilo', '🦅 Reptil volador', 'No era exactamente un dinosaurio, ¡sino un reptil volador! Sus alas estaban hechas de piel estirada y volaba por los cielos buscando peces para comer.'),
    ('Anquilosaurio', '🐢 El tanque viviente', 'Estaba cubierto de pies a cabeza con una armadura de hueso muy dura. En su cola tenía una bola de hueso gigante que usaba como un martillo de defensa.'),
    ('Espinosaurio', '🐊 Nadador gigante', 'Más grande que el T-Rex. Tenía una gran vela en su espalda y un hocico parecido al de los cocodrilos. ¡Era un excelente nadador y atrapaba peces enormes!')
]
dino_html = html_header.format(
    title='Dinosaurios', color1='#ffb74d', color2='#f57c00',
    hero_title='¡El Mundo Prehistórico!', hero_sub='Los dinosaurios más asombrosos',
    narrador='¡Bienvenido al mundo de los dinosaurios! Prepárate para viajar al pasado y conocer a los lagartos gigantes que dominaban la Tierra hace millones de años.'
)
for a in dinos_data: dino_html += create_card(a[0], a[1], a[2], '#e65100', 'dinosaurios')
dino_html += html_footer
with open('dinosaurios/index.html', 'w', encoding='utf-8') as f: f.write(dino_html)

print('Successfully generated HTMLs!')
