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

# DATOS FAUNA
datos_fauna = {
    'titulo_pagina': 'Fauna',
    'gradiente': 'linear-gradient(135deg, #66bb6a 0%, #388e3c 100%)',
    'titulo_hero': 'Fauna Terrestre',
    'subtitulo_hero': 'Descubre los increíbles animales terrestres',
    'audio_hero': 'Bienvenido a la sección de Fauna. Aquí conocerás pumas, zorros y guanacos.'
}
items_fauna = [
    {'imagen': 'puma.png', 'titulo': 'Puma', 'emoji': '🐆', 'etiqueta': 'El gran cazador', 'color': '#795548', 'texto': 'El puma es el felino más grande de Chile. Es un excelente saltador y corre muy rápido. Su pelaje es de color café o gris.', 'audio': 'El puma es el felino más grande de Chile. Es un excelente saltador y corre muy rápido. Su pelaje es de color café o gris.'},
    {'imagen': 'guanaco.png', 'titulo': 'Guanaco', 'emoji': '🦙', 'etiqueta': 'Camélido andino', 'color': '#ff9800', 'texto': 'El guanaco vive en la estepa y la montaña. Puede correr a 50 km/h y saltar cercos. Su lana es muy suave.', 'audio': 'El guanaco vive en la estepa y la montaña. Puede correr muy rápido y saltar cercos. Su lana es muy suave.'},
    {'imagen': 'zorro-culpeo.png', 'titulo': 'Zorro Culpeo', 'emoji': '🦊', 'etiqueta': 'Zorro grande', 'color': '#e65100', 'texto': 'Es el zorro más grande de Chile. Tiene patas rojizas y una larga cola peluda. Caza conejos y pequeños roedores.', 'audio': 'Es el zorro más grande de Chile. Tiene patas rojizas y una larga cola peluda. Caza conejos y pequeños roedores.'},
    {'imagen': 'zorro-chilla.png', 'titulo': 'Zorro Chilla', 'emoji': '🦊', 'etiqueta': 'Zorro pequeño', 'color': '#f57c00', 'texto': 'Más pequeño que el culpeo. Es de color grisáceo y habita en los valles. Es muy ágil e inteligente.', 'audio': 'Más pequeño que el culpeo. Es de color grisáceo y habita en los valles. Es muy ágil e inteligente.'},
    {'imagen': 'huemul.png', 'titulo': 'Huemul', 'emoji': '🦌', 'etiqueta': 'Ciervo patagónico', 'color': '#8d6e63', 'texto': 'Es un ciervo nativo que está en nuestro escudo nacional. Vive en la cordillera nevada y está en peligro de extinción.', 'audio': 'Es un ciervo nativo que está en nuestro escudo nacional. Vive en la cordillera nevada y está en peligro de extinción.'},
    {'imagen': 'pudu.png', 'titulo': 'Pudú', 'emoji': '🦌', 'etiqueta': 'El más pequeñito', 'color': '#a1887f', 'texto': '¡Es uno de los ciervos más pequeños del mundo! Se esconde entre los arbustos para protegerse de los depredadores.', 'audio': '¡Es uno de los ciervos más pequeños del mundo! Se esconde entre los arbustos para protegerse de los depredadores.'},
    {'imagen': 'chingue.png', 'titulo': 'Chingue', 'emoji': '🦨', 'etiqueta': 'Zorrillo apestoso', 'color': '#212121', 'texto': 'El chingue es nuestro zorrillo. Cuando se asusta, levanta la cola y lanza un líquido que huele muy muy mal.', 'audio': 'El chingue es nuestro zorrillo. Cuando se asusta, levanta la cola y lanza un líquido que huele muy muy mal.'},
    {'imagen': 'armadillo.png', 'titulo': 'Armadillo', 'emoji': '🛡️', 'etiqueta': 'Armadura natural', 'color': '#8d6e63', 'texto': 'También conocido como peludo o mulita. Tiene una coraza dura en su espalda para protegerse de los ataques.', 'audio': 'También conocido como peludo o mulita. Tiene una coraza dura en su espalda para protegerse de los ataques.'},
    {'imagen': 'gato-geoffroy.png', 'titulo': 'Gato de Geoffroy', 'emoji': '🐆', 'etiqueta': 'Gato salvaje', 'color': '#558b2f', 'texto': 'Un hermoso gato salvaje manchado que vive en los bosques patagónicos. Es solitario y caza durante la noche.', 'audio': 'Un hermoso gato salvaje manchado que vive en los bosques patagónicos. Es solitario y caza durante la noche.'},
    {'imagen': 'lagartija-sarmiento.png', 'titulo': 'Lagartija de Sarmiento', 'emoji': '🦎', 'etiqueta': 'Reptil local', 'color': '#00695c', 'texto': 'En invierno hiberna escondida bajo las piedras. Lo asombroso es que cría sus huevecillos dentro de su barriguita.', 'audio': 'En invierno hiberna escondida bajo las piedras. Lo asombroso es que cría sus huevecillos dentro de su barriguita.'},
    {'imagen': 'murcielago-orejas.png', 'titulo': 'Murciélago Orejudo', 'emoji': '🦇', 'etiqueta': 'Acróbata nocturno', 'color': '#4527a0', 'texto': 'Vuela de noche cazando polillas. Usa el sonido como un radar para no chocar y encontrar su comida.', 'audio': 'Vuela de noche cazando polillas. Usa el sonido como un radar para no chocar y encontrar su comida.'},
    {'imagen': 'monito-monte.png', 'titulo': 'Monito del Monte', 'emoji': '🐒', 'etiqueta': 'Fósil viviente', 'color': '#795548', 'texto': 'No es un mono, es un marsupial pequeñito (como los canguros). Lleva a sus crías en una bolsita en su barriga.', 'audio': 'No es un mono, es un marsupial pequeñito, familiar de los canguros. Lleva a sus crías en una bolsita en su barriga.'},
    {'imagen': 'coipo.png', 'titulo': 'Coipo', 'emoji': '🦦', 'etiqueta': 'Nadador experto', 'color': '#8d6e63', 'texto': 'Es un roedor gigante que vive en los lagos. Tiene patas palmeadas como los patos para nadar súper rápido.', 'audio': 'Es un roedor gigante que vive en los lagos. Tiene patas palmeadas como los patos para nadar súper rápido.'},
    {'imagen': 'tuco-tuco.png', 'titulo': 'Tuco-Tuco', 'emoji': '🐹', 'etiqueta': 'Excavador', 'color': '#ffa000', 'texto': 'Vive bajo tierra haciendo túneles. Se llama así porque hace un ruido que suena "tuc-tuc-tuc" bajo la tierra.', 'audio': 'Vive bajo tierra haciendo túneles. Se llama así porque hace un ruido que suena tuc tuc tuc bajo la tierra.'},
    {'imagen': 'vizcacha.png', 'titulo': 'Vizcacha', 'emoji': '🐇', 'etiqueta': 'Conejo andino', 'color': '#9e9e9e', 'texto': 'Parece un conejo con cola de ardilla. Le encanta tomar sol sobre las grandes rocas en las montañas altas.', 'audio': 'Parece un conejo con cola de ardilla. Le encanta tomar sol sobre las grandes rocas en las montañas altas.'},
    {'imagen': 'gato-colocolo.png', 'titulo': 'Gato Colocolo', 'emoji': '🐈', 'etiqueta': 'Felino misterioso', 'color': '#4e342e', 'texto': 'Un gato muy tímido con pelaje grueso. Vive en la alta cordillera y es muy difícil de ver en la naturaleza.', 'audio': 'Un gato muy tímido con pelaje grueso. Vive en la alta cordillera y es muy difícil de ver en la naturaleza.'},
    {'imagen': 'quirquincho.png', 'titulo': 'Quirquincho', 'emoji': '🛡️', 'etiqueta': 'Armadillo peludo', 'color': '#6d4c41', 'texto': 'Familiar del armadillo. Puede hacerse una bolita perfecta cuando se siente en peligro, quedando protegido.', 'audio': 'Familiar del armadillo. Puede hacerse una bolita perfecta cuando se siente en peligro, quedando protegido por su coraza.'},
    {'imagen': 'zorrillo-patagonico.png', 'titulo': 'Zorrillo Patagónico', 'emoji': '🦨', 'etiqueta': 'Cola blanca', 'color': '#424242', 'texto': 'Se pasea por la estepa de noche. A pesar de su olor, es un gran controlador de plagas porque come muchos insectos.', 'audio': 'Se pasea por la estepa de noche. A pesar de su olor, es un gran controlador de plagas porque come muchos insectos.'},
    {'imagen': 'huroncito.png', 'titulo': 'Huroncito Patagónico', 'emoji': '🦦', 'etiqueta': 'Pequeño cazador', 'color': '#d7ccc8', 'texto': 'Largo, delgadito y muy veloz. Entra por los agujeros de otros animales buscando comida en la estepa.', 'audio': 'Largo, delgadito y muy veloz. Entra por los agujeros de otros animales buscando comida en la estepa.'},
    {'imagen': 'sapito-cuatro-ojos.png', 'titulo': 'Sapito de 4 Ojos', 'emoji': '🐸', 'etiqueta': 'Anfibio engañoso', 'color': '#388e3c', 'texto': 'No tiene 4 ojos de verdad. Tiene dos manchas que parecen ojos en sus ancas para asustar a los depredadores.', 'audio': 'No tiene 4 ojos de verdad. Tiene dos manchas que parecen ojos en sus piernas traseras para asustar a los depredadores.'},
]

generar_html('fauna', datos_fauna, items_fauna)
