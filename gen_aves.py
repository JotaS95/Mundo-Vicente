import os

html_template = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Mundo de Vicente - {titulo_pagina}</title>
  <link rel="stylesheet" href="../style.css">
</head>
<body>

<!-- ========== NAVEGACIÓN ========== -->
<nav class="nav-principal" id="nav">
  <div class="nav-contenido">
    <a href="../index.html" class="nav-logo">
      <img src="../img/general/png-pepe.png" alt="Pepe">
      <span class="nav-logo-texto">Mundo de Vicente</span>
    </a>
    <button class="nav-hamburguesa" id="btnHamburguesa" onclick="toggleMenu()" aria-label="Abrir menú">☰</button>
    <ul class="nav-menu" id="navMenu">
      <li><a href="../fauna/index.html"><span class="nav-emoji">🐧</span> Fauna</a></li>
      <li><a href="../aves/index.html"><span class="nav-emoji">🦅</span> Aves</a></li>
      <li><a href="../flora/index.html"><span class="nav-emoji">🌿</span> Flora</a></li>
      <li><a href="../carnivoras/index.html"><span class="nav-emoji">🪴</span> Carnívoras</a></li>
      <li><a href="../dinosaurios/index.html"><span class="nav-emoji">🦕</span> Dinosaurios</a></li>
      <li><a href="../insectos/index.html"><span class="nav-emoji">🦋</span> Insectos</a></li>
      <li><a href="../marinos/index.html"><span class="nav-emoji">🐋</span> Océano</a></li>
      <li><a href="../mascotas/index.html"><span class="nav-emoji">🐱</span> Mascotas</a></li>
      <li><a href="../arboles/index.html"><span class="nav-emoji">🌳</span> Árboles</a></li>
      <li><a href="../octonautas/index.html"><span class="nav-emoji">🚢</span> Octonautas</a></li>
      <li><a href="../juegos/index.html"><span class="nav-emoji">🎮</span> Zona de Juegos</a></li>
    </ul>
  </div>
</nav>

<section class="hero-seccion" style="background: {gradiente};">
  <div class="hero-contenido">
    <h1 class="hero-titulo">{titulo_hero}</h1>
    <p class="hero-subtitulo">{subtitulo_hero}</p>
    <button class="btn-narrador" onclick="leerTexto('{audio_hero}', this)">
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
{tarjetas}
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

def generar_html(categoria, datos_categoria, items):
    tarjetas_html = ""
    for item in items:
        tarjetas_html += f"""
        <div class="tarjeta aparicion">
          <div class="tarjeta-imagen"><img src="../img/{categoria}/{item['imagen']}" alt="{item['titulo']}"></div>
          <div class="tarjeta-cuerpo">
            <div class="tarjeta-etiqueta" style="background:{item['color']};color:#fff;">{item['emoji']} {item['etiqueta']}</div>
            <h3 class="tarjeta-titulo">{item['titulo']}</h3>
            <p class="tarjeta-texto">{item['texto']}</p>
            <button class="btn-narrador-footer" style="margin-top:12px;font-size:0.82rem;"
              onclick="leerTexto('{item['audio']}', this)">
              <span class="icono-voz">🔊</span> Escuchar
            </button>
          </div>
        </div>
"""
    
    html_final = html_template.format(
        titulo_pagina=datos_categoria['titulo_pagina'],
        gradiente=datos_categoria['gradiente'],
        titulo_hero=datos_categoria['titulo_hero'],
        subtitulo_hero=datos_categoria['subtitulo_hero'],
        audio_hero=datos_categoria['audio_hero'],
        tarjetas=tarjetas_html
    )
    
    os.makedirs(categoria, exist_ok=True)
    with open(f"{categoria}/index.html", "w", encoding="utf-8") as f:
        f.write(html_final)
    print(f"Generado {categoria}/index.html con {len(items)} tarjetas.")

datos_aves = {
    'titulo_pagina': 'Aves',
    'gradiente': 'linear-gradient(135deg, #4fc3f7 0%, #0288d1 100%)',
    'titulo_hero': '¡Las Aves Voladoras!',
    'subtitulo_hero': 'Descubre los pájaros más increíbles',
    'audio_hero': 'Bienvenido a la sección de Aves. ¡Aquí conocerás pájaros fantásticos, desde pequeños picaflores hasta águilas gigantes!'
}
items_aves = [
    {'imagen': 'aguila-chilena.png', 'titulo': 'Águila Chilena', 'emoji': '🦅', 'etiqueta': 'Cazadora rapaz', 'color': '#0288d1', 'texto': 'Es una de las aves rapaces más grandes de Chile. Caza roedores y serpientes desde el cielo con su increíble visión.', 'audio': 'Águila Chilena. Es una de las aves rapaces más grandes de Chile. Caza roedores y serpientes desde el cielo con su increíble visión.'},
    {'imagen': 'cachudito.png', 'titulo': 'Cachudito', 'emoji': '🐦', 'etiqueta': 'Pajarito pequeño', 'color': '#0288d1', 'texto': 'Un pajarito muy inquieto y pequeño que tiene un copete o cuernitos de plumas en su cabeza.', 'audio': 'Cachudito. Un pajarito muy inquieto y pequeño que tiene un copete o cuernitos de plumas en su cabeza.'},
    {'imagen': 'carpinterito.png', 'titulo': 'Carpinterito', 'emoji': '🪵', 'etiqueta': 'Carpintero menor', 'color': '#0288d1', 'texto': 'El pájaro carpintero más pequeño. Trepa los troncos buscando insectos debajo de la corteza de los árboles.', 'audio': 'Carpinterito. El pájaro carpintero más pequeño. Trepa los troncos buscando insectos debajo de la corteza de los árboles.'},
    {'imagen': 'cernicalo.png', 'titulo': 'Cernícalo', 'emoji': '🦅', 'etiqueta': 'Rapaz veloz', 'color': '#0288d1', 'texto': 'Un pequeño halcón muy rápido que puede quedarse flotando en el aire mientras busca a su presa en el suelo.', 'audio': 'Cernícalo. Un pequeño halcón muy rápido que puede quedarse flotando en el aire mientras busca a su presa en el suelo.'},
    {'imagen': 'chercan.png', 'titulo': 'Chercán', 'emoji': '🐦', 'etiqueta': 'Cantarín', 'color': '#0288d1', 'texto': 'Un ave pequeñita de color café que canta muy fuerte. Siempre levanta su colita cuando está posado.', 'audio': 'Chercán. Un ave pequeñita de color café que canta muy fuerte. Siempre levanta su colita cuando está posado.'},
    {'imagen': 'chincol.png', 'titulo': 'Chincol', 'emoji': '🐦', 'etiqueta': 'Ave con collar', 'color': '#0288d1', 'texto': 'Muy común en los campos y jardines. El macho tiene un hermoso collar de color canela en el cuello.', 'audio': 'Chincol. Muy común en los campos y jardines. El macho tiene un hermoso collar de color canela en el cuello.'},
    {'imagen': 'chuncho.png', 'titulo': 'Chuncho', 'emoji': '🦉', 'etiqueta': 'Búho diurno', 'color': '#0288d1', 'texto': 'Un búho muy pequeño que también sale de día. Es un gran cazador a pesar de su tamaño diminuto.', 'audio': 'Chuncho. Un búho muy pequeño que también sale de día. Es un gran cazador a pesar de su tamaño diminuto.'},
    {'imagen': 'diuquita.png', 'titulo': 'Diuquita', 'emoji': '🐦', 'etiqueta': 'Gris y blanca', 'color': '#0288d1', 'texto': 'Un pájaro gris y blanco muy amigable que anda en bandadas. Su canto anuncia el amanecer.', 'audio': 'Diuquita. Un pájaro gris y blanco muy amigable que anda en bandadas. Su canto anuncia el amanecer.'},
    {'imagen': 'halcon-peregrino.png', 'titulo': 'Halcón Peregrino', 'emoji': '⚡', 'etiqueta': 'El más rápido', 'color': '#0288d1', 'texto': '¡El animal más rápido del planeta! Cuando cae en picada para cazar puede alcanzar los 300 kilómetros por hora.', 'audio': 'Halcón Peregrino. ¡El animal más rápido del planeta! Cuando cae en picada para cazar puede alcanzar los 300 kilómetros por hora.'},
    {'imagen': 'lechuza-blanca.png', 'titulo': 'Lechuza Blanca', 'emoji': '🦉', 'etiqueta': 'Ave nocturna', 'color': '#0288d1', 'texto': 'Tiene la cara en forma de corazón y plumas blancas. Vuela sin hacer nada de ruido para cazar ratones de noche.', 'audio': 'Lechuza Blanca. Tiene la cara en forma de corazón y plumas blancas. Vuela sin hacer nada de ruido para cazar ratones de noche.'},
    {'imagen': 'loica.png', 'titulo': 'Loica', 'emoji': '❤️', 'etiqueta': 'Pecho rojo', 'color': '#0288d1', 'texto': 'Se reconoce por su hermoso pecho rojo intenso. Vive en campos abiertos y hace su nido en el suelo.', 'audio': 'Loica. Se reconoce por su hermoso pecho rojo intenso. Vive en campos abiertos y hace su nido en el suelo.'},
    {'imagen': 'picaflor.png', 'titulo': 'Picaflor', 'emoji': '🌺', 'etiqueta': 'Vuelo mágico', 'color': '#0288d1', 'texto': 'Vuela tan rápido que sus alas zumban. Puede volar hacia atrás y se alimenta del néctar de las flores.', 'audio': 'Picaflor. Vuela tan rápido que sus alas zumban. Puede volar hacia atrás y se alimenta del néctar de las flores.'},
    {'imagen': 'tordo.png', 'titulo': 'Tordo', 'emoji': '🖤', 'etiqueta': 'Pájaro negro', 'color': '#0288d1', 'texto': 'Es de color negro brillante. Le encanta caminar por el pasto buscando insectos y se junta en grupos muy grandes.', 'audio': 'Tordo. Es de color negro brillante. Le encanta caminar por el pasto buscando insectos y se junta en grupos muy grandes.'},
    {'imagen': 'tucuquere.png', 'titulo': 'Tucúquere', 'emoji': '🦉', 'etiqueta': 'El gran búho', 'color': '#0288d1', 'texto': 'Es el búho más grande de Chile. Tiene plumas en la cabeza que parecen cuernos o grandes orejas.', 'audio': 'Tucúquere. Es el búho más grande de Chile. Tiene plumas en la cabeza que parecen cuernos o grandes orejas.'},
    {'imagen': 'turca.png', 'titulo': 'Turca', 'emoji': '🦃', 'etiqueta': 'Caminadora', 'color': '#0288d1', 'texto': 'Una de las aves más típicas. Casi no vuela, prefiere correr rápidamente por el suelo y esconderse en los matorrales.', 'audio': 'Turca. Una de las aves más típicas. Casi no vuela, prefiere correr rápidamente por el suelo y esconderse en los matorrales.'},
    {'imagen': 'bandurria.png', 'titulo': 'Bandurria', 'emoji': '🦤', 'etiqueta': 'Pico largo', 'color': '#0288d1', 'texto': 'Un ave grande con un pico largo y curvo hacia abajo. Lo usa para buscar gusanitos enterrados en el pasto.', 'audio': 'Bandurria. Un ave grande con un pico largo y curvo hacia abajo. Lo usa para buscar gusanitos enterrados en el pasto.'},
    {'imagen': 'flamenco-chileno.png', 'titulo': 'Flamenco Chileno', 'emoji': '🦩', 'etiqueta': 'Rosado y alto', 'color': '#0288d1', 'texto': 'Un ave hermosa de color rosado con patas muy largas. Filtra su comida en las lagunas usando su pico al revés.', 'audio': 'Flamenco Chileno. Un ave hermosa de color rosado con patas muy largas. Filtra su comida en las lagunas usando su pico al revés.'},
    {'imagen': 'pinguino-magallanes.png', 'titulo': 'Pingüino de Magallanes', 'emoji': '🐧', 'etiqueta': 'Ave nadadora', 'color': '#0288d1', 'texto': 'Aunque tiene alas, no vuela en el cielo sino que "vuela" bajo el agua nadando muy rápido para cazar peces.', 'audio': 'Pingüino de Magallanes. Aunque tiene alas, no vuela en el cielo sino que vuela bajo el agua nadando muy rápido para cazar peces.'},
    {'imagen': 'martin-pescador.png', 'titulo': 'Martín Pescador', 'emoji': '🐟', 'etiqueta': 'El pescador', 'color': '#0288d1', 'texto': 'Se sienta en ramas sobre el agua y, cuando ve un pez, se lanza como un clavado perfecto para atraparlo.', 'audio': 'Martín Pescador. Se sienta en ramas sobre el agua y, cuando ve un pez, se lanza como un clavado perfecto para atraparlo.'},
    {'imagen': 'cisne-cuello-negro.png', 'titulo': 'Cisne de Cuello Negro', 'emoji': '🦢', 'etiqueta': 'Elegancia pura', 'color': '#0288d1', 'texto': 'Un hermoso cisne blanco que parece tener un suéter negro en su cuello. Los padres llevan a sus polluelos nadando en su espalda.', 'audio': 'Cisne de Cuello Negro. Un hermoso cisne blanco que parece tener un suéter negro en su cuello. Los padres llevan a sus polluelos nadando en su espalda.'},
]

generar_html('aves', datos_aves, items_aves)
