// juegos.js - Controlador Principal de la Zona de Juegos

const juegosGrid = document.getElementById('juegosGrid');
const juegoActivoContainer = document.getElementById('juegoActivoContainer');
const juegoCanvas = document.getElementById('juegoCanvas');

let juegoNarradorActivo = null;
let currentAudioJuego = null;

const BASE_AUDIO_JUEGO = (document.currentScript && document.currentScript.src)
  ? new URL('../audio/pepe/', document.currentScript.src).href
  : '../audio/pepe/';

function clavePepeJuego(texto) {
  return texto.normalize('NFC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '');
}

function hashTextoJuego(texto) {
  const limpio = clavePepeJuego(texto);
  let h1 = 0x811c9dc5 >>> 0;
  let h2 = 0x811c9dc5 >>> 0;
  for (let i = 0; i < limpio.length; i++) {
    const c = limpio.charCodeAt(i);
    h1 ^= c;
    h1 = Math.imul(h1, 0x01000193) >>> 0;
    h2 ^= (c ^ 0x5a);
    h2 = Math.imul(h2, 0x01000193) >>> 0;
  }
  return h1.toString(16).padStart(8, '0') + h2.toString(16).padStart(8, '0');
}

// ── Pepe en Juegos 🐻 ───────────────────────────────────
function iniciarPepeJuego() {
  const viejo = document.getElementById('pepeJuego');
  if (viejo) viejo.remove();

  const canvas = document.getElementById('juegoCanvas');
  if (!canvas) return;
  canvas.style.position = 'relative';

  const div = document.createElement('div');
  div.id = 'pepeJuego';
  div.innerHTML = `
    <div id="pepeJuegoBurbuja"></div>
    <img id="pepeJuegoImg" src="../img/general/png-pepe.png" alt="Pepe">
  `;
  canvas.appendChild(div);
}

function reaccionPepe(estado, mensaje) {
  const wrap   = document.getElementById('pepeJuego');
  const img    = document.getElementById('pepeJuegoImg');
  const burbuja = document.getElementById('pepeJuegoBurbuja');
  if (!wrap || !img) return;

  // Limpiar estado previo
  wrap.classList.remove('correcto','triste','ganaste');
  void img.offsetWidth; // forzar reflow para reiniciar animación

  wrap.classList.add(estado);

  if (burbuja && mensaje) {
    burbuja.textContent = mensaje;
    burbuja.style.display = 'block';
    // Reiniciar animación de burbuja
    burbuja.style.animation = 'none';
    void burbuja.offsetWidth;
    burbuja.style.animation = '';
    // Ocultar después de 4 segundos (excepto ganaste)
    if (estado !== 'ganaste') {
      clearTimeout(burbuja._timeout);
      burbuja._timeout = setTimeout(() => {
        burbuja.style.display = 'none';
        wrap.classList.remove(estado);
      }, 4000);
    }
  }
}
// ── Fin Pepe Juegos ──────────────────────────────────

let _tokenAudioJuego = 0;

async function hablarJuego(entrada) {
  detenerVozJuego();
  const token = ++_tokenAudioJuego;
  const partes = (Array.isArray(entrada) ? entrada : [entrada])
    .map(x => String(x).trim())
    .filter(Boolean);
  if (partes.length === 0) return;

  // Auto-reacción de Pepe según el contenido
  const t = partes.join(' ').toLowerCase();
  if (/increíble|campeón|fantástico|eres un crack|eres muy inteligente|encontraste todas|lo lograste|perfect/.test(t)) {
    reaccionPepe('ganaste', '🏆 ¡Genial!');
  } else if (/muy bien|correcto|excelente|súper bien|perfecto|genial|lograste|bien vicente/.test(t)) {
    reaccionPepe('correcto', '🎉 ¡Sí!');
  } else if (/^no vicente|ese no|esa no|ese orden|vuelve a contar|casi|mira bien|ese no es|ese número no|esas letras/.test(t)) {
    reaccionPepe('triste', '💪 ¡Tú puedes!');
  }

  juegoNarradorActivo = true;
  for (const parte of partes) {
    if (token !== _tokenAudioJuego) break;
    await new Promise((resolve) => {
      const rutaMp3 = `${BASE_AUDIO_JUEGO}${hashTextoJuego(parte)}.mp3`;
      const audio = new Audio(rutaMp3);
      currentAudioJuego = audio;
      const fin = () => {
        if (currentAudioJuego === audio) currentAudioJuego = null;
        resolve();
      };
      audio.onended = fin;
      audio.onerror = fin;
      audio.play().catch(fin);
    });
  }
  if (token === _tokenAudioJuego) {
    juegoNarradorActivo = false;
  }
}

function detenerVozJuego() {
  _tokenAudioJuego++;
  if (currentAudioJuego) {
    currentAudioJuego.pause();
    currentAudioJuego.currentTime = 0;
    currentAudioJuego = null;
  }
  juegoNarradorActivo = false;
}

function abrirJuego(id) {
  juegosGrid.style.display = 'none';
  juegoActivoContainer.style.display = 'block';
  juegoCanvas.innerHTML = '';
  detenerVozJuego();
  juegoActivoContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });

  switch (id) {
    case 'pizarra': iniciarPizarraMagica(); break;
    case 'dados': iniciarSumaDados(); break;
    case 'parejas': iniciarJuegoParejas(); break;
    case 'adivinanzas': iniciarAdivinanzas(); break;
    case 'silabas': iniciarSilabas(); break;
    case 'letras': iniciarLetras(); break;
    case 'laberinto': iniciarLaberinto(); break;
    case 'completar-silaba': iniciarCompletarSilaba(); break;
    case 'contar-objetos': iniciarContarObjetos(); break;
    case 'ordenar-silabas': iniciarOrdenarSilabas(); break;
    case 'que-falta': iniciarQueFalta(); break;
    case 'mayus-minus': iniciarMayusMin(); break;
    case 'mayor-menor': iniciarMayorMenor(); break;
    case 'intruso': iniciarElIntruso(); break;
    case 'vocal': iniciarAdivinaVocal(); break;
    default: juegoCanvas.innerHTML = '<h2>Juego no encontrado</h2>';
  }
  // Pepe aparece en todos los juegos 🐻
  setTimeout(iniciarPepeJuego, 80);
}

function cerrarJuego() {
  detenerVozJuego();
  // Pepe se despide al cerrar
  const pj = document.getElementById('pepeJuego');
  if (pj) pj.remove();
  juegoActivoContainer.style.display = 'none';
  juegosGrid.style.display = 'grid';
  juegosGrid.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// ==========================================
// JUEGO 1: Pizarra Mágica
// ==========================================
function iniciarPizarraMagica() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #E91E63; margin-bottom: 10px;">🎨 Pizarra Mágica</h2>
    <div style="display: flex; gap: 15px; margin-bottom: 20px;">
      <button id="btnMision" style="background: #FF9800; color: white; border: none; padding: 12px 20px; border-radius: 20px; font-weight: bold; cursor: pointer; font-size: 1.1rem; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">🎲 Pedir una Misión</button>
      <button id="btnBorrarTodo" style="background: #9E9E9E; color: white; border: none; padding: 12px 20px; border-radius: 20px; font-weight: bold; cursor: pointer; font-size: 1.1rem; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">🗑️ Borrar Todo</button>
    </div>
    
    <div style="display: flex; gap: 10px; margin-bottom: 15px; background: #f5f5f5; padding: 10px; border-radius: 20px;">
      <div class="color-btn" style="background: #000000; width: 40px; height: 40px; border-radius: 50%; cursor: pointer; border: 3px solid #ccc;" data-color="#000000"></div>
      <div class="color-btn" style="background: #F44336; width: 40px; height: 40px; border-radius: 50%; cursor: pointer; border: 3px solid transparent;" data-color="#F44336"></div>
      <div class="color-btn" style="background: #2196F3; width: 40px; height: 40px; border-radius: 50%; cursor: pointer; border: 3px solid transparent;" data-color="#2196F3"></div>
      <div class="color-btn" style="background: #4CAF50; width: 40px; height: 40px; border-radius: 50%; cursor: pointer; border: 3px solid transparent;" data-color="#4CAF50"></div>
      <div class="color-btn" style="background: #FFEB3B; width: 40px; height: 40px; border-radius: 50%; cursor: pointer; border: 3px solid transparent;" data-color="#FFEB3B"></div>
      <div class="color-btn" style="background: #9C27B0; width: 40px; height: 40px; border-radius: 50%; cursor: pointer; border: 3px solid transparent;" data-color="#9C27B0"></div>
      
      <div style="width: 2px; background: #ccc; margin: 0 10px;"></div>
      
      <button id="btnGoma" style="background: white; border: 2px solid #ccc; padding: 5px 15px; border-radius: 15px; cursor: pointer; font-size: 1.2rem;">🩹 Goma</button>
      <input type="range" id="grosorPincel" min="2" max="30" value="8" style="margin-left: 15px;">
    </div>
    
    <canvas id="lienzoPizarra" width="800" height="500" style="background: white; border: 4px solid #FF9800; border-radius: 20px; box-shadow: inset 0 0 10px rgba(0,0,0,0.1); touch-action: none; cursor: crosshair; max-width: 100%;"></canvas>
  `;

  const canvas = document.getElementById('lienzoPizarra');
  const ctx = canvas.getContext('2d');
  let dibujando = false;
  let colorActual = '#000000';
  let grosorActual = 8;
  let esGoma = false;

  function getEventPos(e) {
    const rect = canvas.getBoundingClientRect();
    const clientX = e.touches ? e.touches[0].clientX : e.clientX;
    const clientY = e.touches ? e.touches[0].clientY : e.clientY;
    return {
      x: (clientX - rect.left) * (canvas.width / rect.width),
      y: (clientY - rect.top) * (canvas.height / rect.height)
    };
  }

  function iniciarDibujo(e) { e.preventDefault(); dibujando = true; const pos = getEventPos(e); ctx.beginPath(); ctx.moveTo(pos.x, pos.y); }
  function dibujar(e) { e.preventDefault(); if (!dibujando) return; const pos = getEventPos(e); ctx.lineTo(pos.x, pos.y); ctx.strokeStyle = esGoma ? '#ffffff' : colorActual; ctx.lineWidth = grosorActual; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke(); }
  function detenerDibujo() { dibujando = false; ctx.closePath(); }

  canvas.addEventListener('mousedown', iniciarDibujo);
  canvas.addEventListener('mousemove', dibujar);
  canvas.addEventListener('mouseup', detenerDibujo);
  canvas.addEventListener('mouseout', detenerDibujo);
  canvas.addEventListener('touchstart', iniciarDibujo, {passive: false});
  canvas.addEventListener('touchmove', dibujar, {passive: false});
  canvas.addEventListener('touchend', detenerDibujo);

  document.querySelectorAll('.color-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      document.querySelectorAll('.color-btn').forEach(b => b.style.borderColor = 'transparent');
      e.target.style.borderColor = '#333';
      colorActual = e.target.getAttribute('data-color');
      esGoma = false;
      document.getElementById('btnGoma').style.background = 'white';
    });
  });

  document.getElementById('btnGoma').addEventListener('click', (e) => {
    esGoma = true;
    e.target.style.background = '#e0e0e0';
    document.querySelectorAll('.color-btn').forEach(b => b.style.borderColor = 'transparent');
  });

  document.getElementById('grosorPincel').addEventListener('input', (e) => { grosorActual = e.target.value; });

  document.getElementById('btnBorrarTodo').addEventListener('click', () => {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    hablarJuego("¡Pizarra limpia!");
  });

  const misiones = [
    "Dibuja un animal que empiece con la letra P.",
    "Dibuja tu comida favorita.",
    "Dibuja un árbol muy grande con manzanas rojas.",
    "Dibuja un dinosaurio feroz.",
    "Dibuja a tu familia.",
    "Dibuja un sol sonriente y una nube.",
    "Dibuja un perro jugando con una pelota.",
    "Dibuja un auto de color azul.",
    "Dibuja una casa de dos pisos."
  ];

  document.getElementById('btnMision').addEventListener('click', () => {
    const mision = misiones[Math.floor(Math.random() * misiones.length)];
    hablarJuego(["Tu misión es:", mision]);
    let banner = document.getElementById('misionBanner');
    if (!banner) {
      banner = document.createElement('div');
      banner.id = 'misionBanner';
      banner.style.padding = '15px';
      banner.style.background = '#FFF8E1';
      banner.style.border = '2px dashed #FFC107';
      banner.style.borderRadius = '15px';
      banner.style.fontSize = '1.3rem';
      banner.style.fontWeight = 'bold';
      banner.style.marginBottom = '15px';
      banner.style.color = '#333';
      banner.style.width = '100%';
      banner.style.maxWidth = '800px';
      banner.style.textAlign = 'center';
      juegoCanvas.insertBefore(banner, canvas);
    }
    banner.innerHTML = "🎯 <b>Misión:</b> " + mision;
  });
  
  hablarJuego("¡Bienvenido a la Pizarra Mágica! Pide una misión para empezar a dibujar.");
}

function lanzarConfetiBasico() {
  for(let i=0; i<30; i++) {
    let confeti = document.createElement('div');
    confeti.innerHTML = ['✨', '🎉', '🌟', '🎈'][Math.floor(Math.random()*4)];
    confeti.style.position = 'fixed';
    confeti.style.left = Math.random() * window.innerWidth + 'px';
    confeti.style.top = '-50px';
    confeti.style.fontSize = (Math.random() * 20 + 20) + 'px';
    confeti.style.zIndex = 9999;
    confeti.style.pointerEvents = 'none';
    confeti.style.transition = 'transform 2s linear, opacity 2s linear, top 2s linear';
    document.body.appendChild(confeti);
    
    setTimeout(() => {
      confeti.style.top = window.innerHeight + 'px';
      confeti.style.transform = `rotate(${Math.random() * 360}deg) translateX(${Math.random() * 100 - 50}px)`;
      confeti.style.opacity = '0';
    }, 50);
    setTimeout(() => confeti.remove(), 2050);
  }
}

// ==========================================
// JUEGO 2: Suma de Dados
// ==========================================
function iniciarSumaDados() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #4CAF50; margin-bottom: 10px;">🎲 Suma de Dados</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 30px; text-align: center;">¡Cuenta los puntos de los dos dados y elige el resultado correcto!</p>
    <div style="display: flex; gap: 40px; align-items: center; justify-content: center; margin-bottom: 40px; flex-wrap: wrap;">
      <div id="dado1" style="width: 120px; height: 120px; background: white; border-radius: 20px; border: 4px solid #333; display: grid; padding: 15px; gap: 10px; box-shadow: 0 10px 0 #ccc; position: relative;"></div>
      <div style="font-size: 4rem; font-weight: bold; color: #FF9800;">+</div>
      <div id="dado2" style="width: 120px; height: 120px; background: white; border-radius: 20px; border: 4px solid #333; display: grid; padding: 15px; gap: 10px; box-shadow: 0 10px 0 #ccc; position: relative;"></div>
    </div>
    <div id="opcionesSuma" style="display: flex; gap: 15px; flex-wrap: wrap; justify-content: center; max-width: 600px;"></div>
    <div id="mensajeDado" style="margin-top: 30px; font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  let dado1Valor = 0; let dado2Valor = 0; let sumaCorrecta = 0;

  function generarDadoHTML(valor) {
    const dot = '<div style="background: #333; border-radius: 50%; width: 20px; height: 20px;"></div>';
    const b = '<div></div>';
    let grid = '';
    switch(valor) {
      case 1: grid = `${b}${b}${b} ${b}${dot}${b} ${b}${b}${b}`; break;
      case 2: grid = `${dot}${b}${b} ${b}${b}${b} ${b}${b}${dot}`; break;
      case 3: grid = `${dot}${b}${b} ${b}${dot}${b} ${b}${b}${dot}`; break;
      case 4: grid = `${dot}${b}${dot} ${b}${b}${b} ${dot}${b}${dot}`; break;
      case 5: grid = `${dot}${b}${dot} ${b}${dot}${b} ${dot}${b}${dot}`; break;
      case 6: grid = `${dot}${b}${dot} ${dot}${b}${dot} ${dot}${b}${dot}`; break;
    }
    return `<div style="display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: repeat(3, 1fr); width: 100%; height: 100%; align-items: center; justify-items: center;">${grid}</div>`;
  }

  function nuevoReto() {
    dado1Valor = Math.floor(Math.random() * 6) + 1;
    dado2Valor = Math.floor(Math.random() * 6) + 1;
    sumaCorrecta = dado1Valor + dado2Valor;
    
    document.getElementById('dado1').innerHTML = generarDadoHTML(dado1Valor);
    document.getElementById('dado2').innerHTML = generarDadoHTML(dado2Valor);
    document.getElementById('dado1').animate([{transform: 'rotate(-10deg)'}, {transform: 'rotate(10deg)'}, {transform: 'rotate(0)'}], {duration: 400});
    document.getElementById('dado2').animate([{transform: 'rotate(10deg)'}, {transform: 'rotate(-10deg)'}, {transform: 'rotate(0)'}], {duration: 400});

    document.getElementById('mensajeDado').innerHTML = '';

    let opciones = [sumaCorrecta];
    while(opciones.length < 4) {
      let rand = Math.floor(Math.random() * 12) + 2;
      if(!opciones.includes(rand)) opciones.push(rand);
    }
    opciones.sort(() => Math.random() - 0.5);

    const contenedorOpciones = document.getElementById('opcionesSuma');
    contenedorOpciones.innerHTML = '';
    
    opciones.forEach(op => {
      const btn = document.createElement('button');
      btn.textContent = op;
      btn.style.cssText = `background: #2196F3; color: white; border: none; border-radius: 15px; font-size: 2rem; font-weight: bold; width: 80px; height: 80px; cursor: pointer; box-shadow: 0 6px 0 #1976D2; transition: transform 0.1s;`;
      btn.onmousedown = () => btn.style.transform = 'translateY(6px)';
      btn.onmouseup = () => btn.style.transform = 'translateY(0)';
      
      btn.onclick = () => {
        if(op === sumaCorrecta) {
          document.getElementById('mensajeDado').innerHTML = '<span style="color: #4CAF50;">¡Excelente! 🎉</span>';
          hablarJuego(['¡Muy bien Vicente!', dado1Valor, 'más', dado2Valor, 'es igual a', sumaCorrecta]);
          lanzarConfetiBasico();
          setTimeout(nuevoReto, 6500);
        } else {
          document.getElementById('mensajeDado').innerHTML = '<span style="color: #F44336;">Ups, intenta de nuevo.</span>';
          hablarJuego("No Vicente, ese no es el número correcto. Vuelve a contar los puntos uno por uno.");
        }
      };
      contenedorOpciones.appendChild(btn);
    });
    
    hablarJuego(['¿Cuánto es', dado1Valor, 'más', dado2Valor]);
  }
  nuevoReto();
}

// ==========================================
// JUEGO 3: Uniendo Parejas
// ==========================================
function iniciarJuegoParejas() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #8BC34A; margin-bottom: 10px;">🔗 Uniendo Parejas</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 30px; text-align: center;">¡Toca una imagen de la izquierda y luego su pareja de la derecha!</p>
    <div style="display: flex; gap: 50px; justify-content: center; width: 100%; max-width: 600px; margin-bottom: 30px;">
      <div id="columnaIzq" style="display: flex; flex-direction: column; gap: 15px; width: 50%;"></div>
      <div id="columnaDer" style="display: flex; flex-direction: column; gap: 15px; width: 50%;"></div>
    </div>
    <div id="mensajeParejas" style="font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const todasLasParejas = [
    { izq: { emoji: '🐟', nombre: 'Pez' }, der: { emoji: '🥜', nombre: 'Nuez' }, tipo: 'Rima' },
    { izq: { emoji: '🐈', nombre: 'Gato' }, der: { emoji: '👞', nombre: 'Zapato' }, tipo: 'Rima' },
    { izq: { emoji: '🐭', nombre: 'Ratón' }, der: { emoji: '🍋', nombre: 'Limón' }, tipo: 'Rima' },
    { izq: { emoji: '🕷️', nombre: 'Araña' }, der: { emoji: '⛰️', nombre: 'Montaña' }, tipo: 'Rima' },
    { izq: { emoji: '🦆', nombre: 'Pato' }, der: { emoji: '👞', nombre: 'Zapato' }, tipo: 'Rima' },
    { izq: { emoji: '🐰', nombre: 'Conejo' }, der: { emoji: '🪞', nombre: 'Espejo' }, tipo: 'Rima' },
    { izq: { emoji: '🧀', nombre: 'Queso' }, der: { emoji: '🦴', nombre: 'Hueso' }, tipo: 'Rima' },
    { izq: { emoji: '🍎', nombre: 'Manzana' }, der: { emoji: '🔔', nombre: 'Campana' }, tipo: 'Rima' },
    { izq: { emoji: '🍓', nombre: 'Fresa' }, der: { emoji: '🪑', nombre: 'Mesa' }, tipo: 'Rima' },
    { izq: { emoji: '🦶', nombre: 'Pie' }, der: { emoji: '🧦', nombre: 'Calcetín' }, tipo: 'Lógica' },
    { izq: { emoji: '🐶', nombre: 'Perro' }, der: { emoji: '🦴', nombre: 'Hueso' }, tipo: 'Lógica' },
    { izq: { emoji: '🐝', nombre: 'Abeja' }, der: { emoji: '🍯', nombre: 'Miel' }, tipo: 'Lógica' },
    { izq: { emoji: '🐒', nombre: 'Mono' }, der: { emoji: '🍌', nombre: 'Plátano' }, tipo: 'Lógica' },
    { izq: { emoji: '🐄', nombre: 'Vaca' }, der: { emoji: '🥛', nombre: 'Leche' }, tipo: 'Lógica' },
    { izq: { emoji: '🐔', nombre: 'Gallina' }, der: { emoji: '🥚', nombre: 'Huevo' }, tipo: 'Lógica' },
    { izq: { emoji: '🌧️', nombre: 'Lluvia' }, der: { emoji: '☔', nombre: 'Paraguas' }, tipo: 'Lógica' },
    { izq: { emoji: '🦷', nombre: 'Diente' }, der: { emoji: '🪥', nombre: 'Cepillo' }, tipo: 'Lógica' },
    { izq: { emoji: '🔨', nombre: 'Martillo' }, der: { emoji: '🧱', nombre: 'Ladrillo' }, tipo: 'Lógica' },
    { izq: { emoji: '☀️', nombre: 'Sol' }, der: { emoji: '🕶️', nombre: 'Lentes' }, tipo: 'Lógica' },
    { izq: { emoji: '🛌', nombre: 'Cama' }, der: { emoji: '💤', nombre: 'Dormir' }, tipo: 'Lógica' },
    { izq: { emoji: '✏️', nombre: 'Lápiz' }, der: { emoji: '📓', nombre: 'Cuaderno' }, tipo: 'Lógica' }
  ];

  let seleccionIzq = null;
  let seleccionDer = null;
  let parejasEncontradas = 0;

  function barajar(array) { return array.sort(() => Math.random() - 0.5); }

  function renderizarBoton(item, columna, index, originalIndex) {
    const btn = document.createElement('button');
    btn.innerHTML = `<span style="font-size: 3rem;">${item.emoji}</span><br><span style="font-size: 1rem;">${item.nombre}</span>`;
    btn.style.cssText = `background: white; border: 3px solid #ccc; border-radius: 15px; padding: 10px; cursor: pointer; transition: all 0.2s; box-shadow: 0 4px 6px rgba(0,0,0,0.1); width: 100%;`;
    btn.dataset.index = originalIndex;
    btn.dataset.columna = columna;
    btn.onclick = () => {
      if(btn.disabled) return;
      hablarJuego(item.nombre);
      if(columna === 'izq') {
        if(seleccionIzq) seleccionIzq.style.borderColor = '#ccc';
        seleccionIzq = btn;
        btn.style.borderColor = '#2196F3';
      } else {
        if(seleccionDer) seleccionDer.style.borderColor = '#ccc';
        seleccionDer = btn;
        btn.style.borderColor = '#2196F3';
      }
      comprobarPareja();
    };
    return btn;
  }

  function comprobarPareja() {
    if(seleccionIzq && seleccionDer) {
      if(seleccionIzq.dataset.index === seleccionDer.dataset.index) {
        seleccionIzq.style.borderColor = '#4CAF50'; seleccionIzq.style.background = '#E8F5E9'; seleccionIzq.disabled = true;
        seleccionDer.style.borderColor = '#4CAF50'; seleccionDer.style.background = '#E8F5E9'; seleccionDer.disabled = true;
        parejasEncontradas++;
        document.getElementById('mensajeParejas').innerHTML = '<span style="color: #4CAF50;">¡Súper bien! 🎉</span>';
        hablarJuego("¡Súper bien, Vicente! ¡Encontraste una pareja!");
        seleccionIzq = null; seleccionDer = null;
        if(parejasEncontradas === 4) {
          lanzarConfetiBasico();
          hablarJuego("¡Increíble Vicente! ¡Encontraste todas las parejas! ¡Eres un campeón!");
          setTimeout(nuevoJuegoParejas, 5000);
        }
      } else {
        seleccionIzq.style.borderColor = '#F44336'; seleccionDer.style.borderColor = '#F44336';
        document.getElementById('mensajeParejas').innerHTML = '<span style="color: #F44336;">Ups, esas no van juntas.</span>';
        setTimeout(() => {
          if(seleccionIzq) seleccionIzq.style.borderColor = '#ccc';
          if(seleccionDer) seleccionDer.style.borderColor = '#ccc';
          seleccionIzq = null; seleccionDer = null;
          document.getElementById('mensajeParejas').innerHTML = '';
        }, 1000);
      }
    }
  }

  function nuevoJuegoParejas() {
    const colIzq = document.getElementById('columnaIzq'); const colDer = document.getElementById('columnaDer');
    colIzq.innerHTML = ''; colDer.innerHTML = ''; document.getElementById('mensajeParejas').innerHTML = '';
    parejasEncontradas = 0; seleccionIzq = null; seleccionDer = null;
    let seleccionadas = barajar([...todasLasParejas]).slice(0, 4);
    let izqItems = barajar(seleccionadas.map((p, i) => ({ item: p.izq, originalIndex: i })));
    let derItems = barajar(seleccionadas.map((p, i) => ({ item: p.der, originalIndex: i })));
    izqItems.forEach((obj, i) => colIzq.appendChild(renderizarBoton(obj.item, 'izq', i, obj.originalIndex)));
    derItems.forEach((obj, i) => colDer.appendChild(renderizarBoton(obj.item, 'der', i, obj.originalIndex)));
    hablarJuego("Une cada imagen de la izquierda con su pareja correcta a la derecha.");
  }
  nuevoJuegoParejas();
}

// ==========================================
// JUEGO 4: Adivinanzas
// ==========================================
function iniciarAdivinanzas() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #9C27B0; margin-bottom: 10px;">🤔 Adivinanzas</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 20px; text-align: center;">Escucha con atención y adivina quién soy.</p>
    <div style="background: #f3e5f5; border: 2px dashed #9C27B0; border-radius: 20px; padding: 30px; width: 100%; max-width: 600px; margin-bottom: 30px; position: relative;">
      <button id="btnRepetirAdivinanza" style="position: absolute; top: 10px; right: 10px; background: #9C27B0; color: white; border: none; border-radius: 50%; width: 40px; height: 40px; cursor: pointer; font-size: 1.2rem;">🔊</button>
      <p id="textoAdivinanza" style="font-size: 1.5rem; font-weight: bold; color: #333; text-align: center; margin: 0;"></p>
    </div>
    <div id="opcionesAdivinanzas" style="display: flex; gap: 20px; flex-wrap: wrap; justify-content: center; width: 100%; max-width: 600px;"></div>
    <div id="mensajeAdivinanza" style="margin-top: 30px; font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const bancoAdivinanzas = [
    { texto: "Soy verde, me gusta saltar, jugar en el charco y también sé croar. ¿Quién soy?", respuesta: "🐸 Rana", falsas: ["🐶 Perro", "🐱 Gato", "🐭 Ratón", "🐷 Cerdo", "🐻 Oso"] },
    { texto: "Tengo alas de colores y vuelo entre las flores. ¿Quién soy?", respuesta: "🦋 Mariposa", falsas: ["🐝 Abeja", "🦇 Murciélago", "🦅 Águila", "🦉 Búho", "🦟 Mosquito"] },
    { texto: "Soy grande y gris, tengo trompa y colmillo, y en la sabana soy el más pillo. ¿Quién soy?", respuesta: "🐘 Elefante", falsas: ["🦏 Rinoceronte", "🦒 Jirafa", "🦁 León", "🐯 Tigre", "🦓 Cebra"] },
    { texto: "Lenta dicen que es porque asoma la cabeza y las patas a la vez. ¿Quién soy?", respuesta: "🐢 Tortuga", falsas: ["🐌 Caracol", "🐍 Serpiente", "🐊 Cocodrilo", "🦎 Lagartija", "🐸 Rana"] },
    { texto: "Duermo de día, vuelo de noche, y en la cueva yo me escondo. ¿Quién soy?", respuesta: "🦇 Murciélago", falsas: ["🦉 Búho", "🦅 Águila", "🦜 Loro", "🐦 Pájaro", "🦋 Mariposa"] },
    { texto: "Tengo crin y corro veloz, me gusta galopar y relinchar fuerte. ¿Quién soy?", respuesta: "🐴 Caballo", falsas: ["🐄 Vaca", "🐷 Cerdo", "🐑 Oveja", "🐐 Cabra", "🐪 Camello"] },
    { texto: "Llevo mi casa al hombro, camino sin una pata y voy dejando mi huella de plata. ¿Quién soy?", respuesta: "🐌 Caracol", falsas: ["🐢 Tortuga", "🐍 Serpiente", "🐛 Oruga", "🐜 Hormiga", "🦎 Lagartija"] },
    { texto: "Tengo cuello muy largo y manchas en la piel, como hojas muy altas que saben a miel. ¿Quién soy?", respuesta: "🦒 Jirafa", falsas: ["🦓 Cebra", "🐘 Elefante", "🦏 Rinoceronte", "🐪 Camello", "🐅 Tigre"] },
    { texto: "Soy el rey de la selva, mi rugido da miedo y tengo una gran melena. ¿Quién soy?", respuesta: "🦁 León", falsas: ["🐯 Tigre", "🐻 Oso", "🐺 Lobo", "🦊 Zorro", "🐒 Mono"] },
    { texto: "Doy lana para abrigarte y siempre digo beee. ¿Quién soy?", respuesta: "🐑 Oveja", falsas: ["🐐 Cabra", "🐄 Vaca", "🐷 Cerdo", "🐴 Caballo", "🐶 Perro"] },
    { texto: "Me gusta saltar y comer zanahorias, tengo orejas largas y cola de algodón. ¿Quién soy?", respuesta: "🐰 Conejo", falsas: ["🐭 Ratón", "🐿️ Ardilla", "🐹 Hámster", "🦔 Erizo", "🦘 Canguro"] },
    { texto: "Vivo en el mar, soy gigante y lanzo agua por la cabeza. ¿Quién soy?", respuesta: "🐋 Ballena", falsas: ["🐬 Delfín", "🦈 Tiburón", "🐙 Pulpo", "🦀 Cangrejo", "🐢 Tortuga"] },
    { texto: "Tengo ocho brazos y vivo en el fondo del mar. ¿Quién soy?", respuesta: "🐙 Pulpo", falsas: ["🦑 Calamar", "🦀 Cangrejo", "🦐 Camarón", "🦞 Langosta", "🐟 Pez"] }
  ];

  let adivinanzaActual = null;

  function nuevaAdivinanza() {
    document.getElementById('mensajeAdivinanza').innerHTML = '';
    const contenedorOpciones = document.getElementById('opcionesAdivinanzas');
    contenedorOpciones.innerHTML = '';
    adivinanzaActual = bancoAdivinanzas[Math.floor(Math.random() * bancoAdivinanzas.length)];
    document.getElementById('textoAdivinanza').textContent = adivinanzaActual.texto;
    
    let opciones = [adivinanzaActual.respuesta];
    let falsasMezcladas = [...adivinanzaActual.falsas].sort(() => Math.random() - 0.5).slice(0, 2);
    opciones = opciones.concat(falsasMezcladas);
    opciones.sort(() => Math.random() - 0.5);

    opciones.forEach(op => {
      const btn = document.createElement('button');
      btn.innerHTML = `<span style="font-size: 4rem;">${op.split(' ')[0]}</span>`;
      btn.style.cssText = `background: white; border: 4px solid #ccc; border-radius: 20px; width: 120px; height: 120px; cursor: pointer; transition: transform 0.2s; box-shadow: 0 6px 15px rgba(0,0,0,0.1);`;
      btn.onmouseenter = () => btn.style.transform = 'scale(1.1)';
      btn.onmouseleave = () => btn.style.transform = 'scale(1)';
      
      btn.onclick = () => {
        if(op === adivinanzaActual.respuesta) {
          btn.style.borderColor = '#4CAF50'; btn.style.background = '#E8F5E9';
          document.getElementById('mensajeAdivinanza').innerHTML = '<span style="color: #4CAF50;">¡Muy bien! Acertaste. 🎉</span>';
          hablarJuego(["¡Muy bien Vicente!", "La respuesta correcta es", adivinanzaActual.respuesta.split(' ')[1]]);
          lanzarConfetiBasico();
          setTimeout(nuevaAdivinanza, 6500);
        } else {
          btn.style.borderColor = '#F44336';
          document.getElementById('mensajeAdivinanza').innerHTML = '<span style="color: #F44336;">Uy, intenta otra vez.</span>';
          hablarJuego("No Vicente, ese no es. Piensa bien y vuelve a intentarlo.");
          setTimeout(() => btn.style.borderColor = '#ccc', 1000);
        }
      };
      contenedorOpciones.appendChild(btn);
    });
    hablarJuego(adivinanzaActual.texto);
  }
  document.getElementById('btnRepetirAdivinanza').onclick = () => hablarJuego(adivinanzaActual.texto);
  nuevaAdivinanza();
}

// ==========================================
// JUEGO 5: Contador de Sílabas
// ==========================================
function iniciarSilabas() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #2196F3; margin-bottom: 10px;">👏 Contador de Sílabas</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 20px; text-align: center;">Aplaude por cada sílaba y adivina cuántas son.</p>
    <div id="silabaImagen" style="font-size: 6rem; background: #E3F2FD; padding: 20px; border-radius: 50%; width: 150px; height: 150px; display: flex; align-items: center; justify-content: center; margin-bottom: 10px; box-shadow: 0 10px 20px rgba(0,0,0,0.1); cursor: pointer;"></div>
    <h3 id="silabaNombre" style="font-size: 2rem; color: #333; margin-bottom: 30px;"></h3>
    <div id="opcionesSilabas" style="display: flex; gap: 20px; justify-content: center; width: 100%; max-width: 600px;"></div>
    <div id="mensajeSilaba" style="margin-top: 30px; font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const bancoSilabas = [
    { emoji: '☀️', nombre: 'Sol', silabas: 1 },
    { emoji: '🥖', nombre: 'Pan', silabas: 1 },
    { emoji: '🚂', nombre: 'Tren', silabas: 1 },
    { emoji: '🌺', nombre: 'Flor', silabas: 1 },
    { emoji: '🧂', nombre: 'Sal', silabas: 1 },
    { emoji: '🦁', nombre: 'León', silabas: 2 },
    { emoji: '🐱', nombre: 'Gato', silabas: 2 },
    { emoji: '🐶', nombre: 'Perro', silabas: 2 },
    { emoji: '🏠', nombre: 'Casa', silabas: 2 },
    { emoji: '🌳', nombre: 'Árbol', silabas: 2 },
    { emoji: '🍎', nombre: 'Manzana', silabas: 3 },
    { emoji: '🍅', nombre: 'Tomate', silabas: 3 },
    { emoji: '🍌', nombre: 'Plátano', silabas: 3 },
    { emoji: '👟', nombre: 'Zapato', silabas: 3 },
    { emoji: '🎸', nombre: 'Guitarra', silabas: 3 },
    { emoji: '🐘', nombre: 'Elefante', silabas: 4 },
    { emoji: '🦋', nombre: 'Mariposa', silabas: 4 },
    { emoji: '🚲', nombre: 'Bicicleta', silabas: 4 },
    { emoji: '📺', nombre: 'Televisión', silabas: 4 },
    { emoji: '💻', nombre: 'Computador', silabas: 4 },
    { emoji: '🚁', nombre: 'Helicóptero', silabas: 5 },
    { emoji: '🦛', nombre: 'Hipopótamo', silabas: 5 },
    { emoji: '🧊', nombre: 'Refrigerador', silabas: 5 }
  ];

  let objActual = null;

  function nuevaPalabraSilabas() {
    document.getElementById('mensajeSilaba').innerHTML = '';
    const contenedorOpciones = document.getElementById('opcionesSilabas');
    contenedorOpciones.innerHTML = '';
    
    objActual = bancoSilabas[Math.floor(Math.random() * bancoSilabas.length)];
    document.getElementById('silabaImagen').innerHTML = objActual.emoji;
    document.getElementById('silabaNombre').textContent = objActual.nombre;
    
    document.getElementById('silabaImagen').onclick = () => {
      document.getElementById('silabaImagen').animate([{transform: 'scale(1)'}, {transform: 'scale(1.2)'}, {transform: 'scale(1)'}], {duration: 300});
      hablarJuego(objActual.nombre);
    };

    for(let i=1; i<=5; i++) {
      const btn = document.createElement('button');
      let aplausos = '';
      for(let j=0; j<i; j++) aplausos += '👏';
      
      btn.innerHTML = `<span style="font-size: 2rem;">${i}</span><br><span style="font-size: 1rem;">${aplausos}</span>`;
      btn.style.cssText = `background: white; border: 3px solid #2196F3; border-radius: 15px; padding: 10px; width: 90px; height: 90px; cursor: pointer; transition: transform 0.2s; box-shadow: 0 4px 0 #1976D2;`;
      btn.onmousedown = () => btn.style.transform = 'translateY(4px)';
      btn.onmouseup = () => btn.style.transform = 'translateY(0)';
      
      btn.onclick = () => {
        if(i === objActual.silabas) {
          btn.style.background = '#4CAF50'; btn.style.borderColor = '#388E3C'; btn.style.color = 'white';
          document.getElementById('mensajeSilaba').innerHTML = '<span style="color: #4CAF50;">¡Perfecto! 🎉</span>';
          hablarJuego(['¡Muy bien Vicente!', objActual.nombre, 'tiene', i, 'sílabas.']);
          lanzarConfetiBasico();
          setTimeout(nuevaPalabraSilabas, 6000);
        } else {
          btn.style.background = '#F44336'; btn.style.borderColor = '#D32F2F'; btn.style.color = 'white';
          document.getElementById('mensajeSilaba').innerHTML = '<span style="color: #F44336;">Intenta contar de nuevo.</span>';
          hablarJuego("No Vicente, esa no es la cantidad correcta. Aplaude una vez por cada parte de la palabra.");
          setTimeout(() => { btn.style.background = 'white'; btn.style.borderColor = '#2196F3'; btn.style.color = 'black'; }, 1000);
        }
      };
      contenedorOpciones.appendChild(btn);
    }
    hablarJuego(['¿Cuántas sílabas tiene la palabra', objActual.nombre]);
  }
  nuevaPalabraSilabas();
}

// ==========================================
// JUEGO 6: Detective de Letras
// ==========================================
function iniciarLetras() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #FF5722; margin-bottom: 10px;">🔤 Detective de Letras</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 20px; text-align: center;">¿Qué animal u objeto empieza con esta letra?</p>
    <div id="letraGrande" style="font-size: 7rem; font-weight: 900; color: #FF5722; font-family: monospace; background: #FBE9E7; width: 160px; height: 160px; display: flex; align-items: center; justify-content: center; border-radius: 20px; border: 6px dashed #FF5722; margin-bottom: 40px; cursor: pointer;"></div>
    <div id="opcionesLetras" style="display: flex; gap: 30px; justify-content: center; width: 100%; max-width: 600px;"></div>
    <div id="mensajeLetras" style="margin-top: 30px; font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const bancoLetras = [
    { letra: 'A', objeto: { emoji: '🐝', nombre: 'Abeja' }, falsos: [{ emoji: '🐘', nombre: 'Elefante' }, { emoji: '🐒', nombre: 'Mono' }, { emoji: '🐢', nombre: 'Tortuga' }, { emoji: '🐸', nombre: 'Rana' }] },
    { letra: 'A', objeto: { emoji: '🦅', nombre: 'Águila' }, falsos: [{ emoji: '🐧', nombre: 'Pingüino' }, { emoji: '🦆', nombre: 'Pato' }, { emoji: '🦉', nombre: 'Búho' }, { emoji: '🦜', nombre: 'Loro' }] },
    { letra: 'B', objeto: { emoji: '🐋', nombre: 'Ballena' }, falsos: [{ emoji: '🐬', nombre: 'Delfín' }, { emoji: '🦈', nombre: 'Tiburón' }, { emoji: '🐟', nombre: 'Pez' }, { emoji: '🐙', nombre: 'Pulpo' }] },
    { letra: 'C', objeto: { emoji: '🐴', nombre: 'Caballo' }, falsos: [{ emoji: '🐄', nombre: 'Vaca' }, { emoji: '🐷', nombre: 'Cerdo' }, { emoji: '🐑', nombre: 'Oveja' }, { emoji: '🐐', nombre: 'Cabra' }] },
    { letra: 'D', objeto: { emoji: '🐬', nombre: 'Delfín' }, falsos: [{ emoji: '🐋', nombre: 'Ballena' }, { emoji: '🦈', nombre: 'Tiburón' }, { emoji: '🐙', nombre: 'Pulpo' }, { emoji: '🦀', nombre: 'Cangrejo' }] },
    { letra: 'E', objeto: { emoji: '🐘', nombre: 'Elefante' }, falsos: [{ emoji: '🐶', nombre: 'Perro' }, { emoji: '🐍', nombre: 'Serpiente' }, { emoji: '🐯', nombre: 'Tigre' }, { emoji: '🐻', nombre: 'Oso' }] },
    { letra: 'E', objeto: { emoji: '🦔', nombre: 'Erizo' }, falsos: [{ emoji: '🐿️', nombre: 'Ardilla' }, { emoji: '🐭', nombre: 'Ratón' }, { emoji: '🐰', nombre: 'Conejo' }, { emoji: '🐹', nombre: 'Hámster' }] },
    { letra: 'F', objeto: { emoji: '🦩', nombre: 'Flamenco' }, falsos: [{ emoji: '🦢', nombre: 'Cisne' }, { emoji: '🦚', nombre: 'Pavo' }, { emoji: '🦅', nombre: 'Águila' }, { emoji: '🦆', nombre: 'Pato' }] },
    { letra: 'G', objeto: { emoji: '🐱', nombre: 'Gato' }, falsos: [{ emoji: '🐶', nombre: 'Perro' }, { emoji: '🐭', nombre: 'Ratón' }, { emoji: '🐰', nombre: 'Conejo' }, { emoji: '🐹', nombre: 'Hámster' }] },
    { letra: 'H', objeto: { emoji: '🐜', nombre: 'Hormiga' }, falsos: [{ emoji: '🐝', nombre: 'Abeja' }, { emoji: '🦋', nombre: 'Mariposa' }, { emoji: '🕷️', nombre: 'Araña' }, { emoji: '🦟', nombre: 'Mosquito' }] },
    { letra: 'I', objeto: { emoji: '🦎', nombre: 'Iguana' }, falsos: [{ emoji: '🦉', nombre: 'Búho' }, { emoji: '🐱', nombre: 'Gato' }, { emoji: '🐍', nombre: 'Serpiente' }, { emoji: '🐸', nombre: 'Rana' }] },
    { letra: 'J', objeto: { emoji: '🦒', nombre: 'Jirafa' }, falsos: [{ emoji: '🦓', nombre: 'Cebra' }, { emoji: '🐘', nombre: 'Elefante' }, { emoji: '🦏', nombre: 'Rinoceronte' }, { emoji: '🐪', nombre: 'Camello' }] },
    { letra: 'L', objeto: { emoji: '🦁', nombre: 'León' }, falsos: [{ emoji: '🐯', nombre: 'Tigre' }, { emoji: '🐻', nombre: 'Oso' }, { emoji: '🐺', nombre: 'Lobo' }, { emoji: '🦊', nombre: 'Zorro' }] },
    { letra: 'M', objeto: { emoji: '🐒', nombre: 'Mono' }, falsos: [{ emoji: '🦁', nombre: 'León' }, { emoji: '🐯', nombre: 'Tigre' }, { emoji: '🐻', nombre: 'Oso' }, { emoji: '🐺', nombre: 'Lobo' }] },
    { letra: 'O', objeto: { emoji: '🐻', nombre: 'Oso' }, falsos: [{ emoji: '🦊', nombre: 'Zorro' }, { emoji: '🐸', nombre: 'Rana' }, { emoji: '🐺', nombre: 'Lobo' }, { emoji: '🐗', nombre: 'Jabalí' }] },
    { letra: 'P', objeto: { emoji: '🐶', nombre: 'Perro' }, falsos: [{ emoji: '🐱', nombre: 'Gato' }, { emoji: '🐭', nombre: 'Ratón' }, { emoji: '🐰', nombre: 'Conejo' }, { emoji: '🐹', nombre: 'Hámster' }] },
    { letra: 'R', objeto: { emoji: '🐭', nombre: 'Ratón' }, falsos: [{ emoji: '🐱', nombre: 'Gato' }, { emoji: '🐶', nombre: 'Perro' }, { emoji: '🐰', nombre: 'Conejo' }, { emoji: '🐹', nombre: 'Hámster' }] },
    { letra: 'S', objeto: { emoji: '🐍', nombre: 'Serpiente' }, falsos: [{ emoji: '🦎', nombre: 'Iguana' }, { emoji: '🐸', nombre: 'Rana' }, { emoji: '🐢', nombre: 'Tortuga' }, { emoji: '🐊', nombre: 'Cocodrilo' }] },
    { letra: 'T', objeto: { emoji: '🐯', nombre: 'Tigre' }, falsos: [{ emoji: '🦁', nombre: 'León' }, { emoji: '🐻', nombre: 'Oso' }, { emoji: '🐺', nombre: 'Lobo' }, { emoji: '🦊', nombre: 'Zorro' }] },
    { letra: 'U', objeto: { emoji: '🦄', nombre: 'Unicornio' }, falsos: [{ emoji: '🐴', nombre: 'Caballo' }, { emoji: '🐄', nombre: 'Vaca' }, { emoji: '🐑', nombre: 'Oveja' }, { emoji: '🐐', nombre: 'Cabra' }] },
    { letra: 'V', objeto: { emoji: '🐄', nombre: 'Vaca' }, falsos: [{ emoji: '🐴', nombre: 'Caballo' }, { emoji: '🐷', nombre: 'Cerdo' }, { emoji: '🐑', nombre: 'Oveja' }, { emoji: '🐐', nombre: 'Cabra' }] },
    { letra: 'Z', objeto: { emoji: '🦊', nombre: 'Zorro' }, falsos: [{ emoji: '🐺', nombre: 'Lobo' }, { emoji: '🐻', nombre: 'Oso' }, { emoji: '🐯', nombre: 'Tigre' }, { emoji: '🦁', nombre: 'León' }] }
  ];

  let objActual = null;

  function nuevaMisionLetras() {
    document.getElementById('mensajeLetras').innerHTML = '';
    const contenedorOpciones = document.getElementById('opcionesLetras');
    contenedorOpciones.innerHTML = '';
    
    objActual = bancoLetras[Math.floor(Math.random() * bancoLetras.length)];
    document.getElementById('letraGrande').textContent = objActual.letra;
    document.getElementById('letraGrande').onclick = () => {
      document.getElementById('letraGrande').animate([{transform: 'rotate(-10deg)'}, {transform: 'rotate(10deg)'}, {transform: 'rotate(0)'}], {duration: 300});
      hablarJuego(["Letra", objActual.letra]);
    };

    // CORRECCIÓN: Filtrar falsos que empiecen con la misma letra que la correcta
    let falsasFiltradas = [...objActual.falsos].filter(f => !f.nombre.toUpperCase().startsWith(objActual.letra));
    // Si después de filtrar no hay suficientes, usar los que no están ya seleccionados
    if (falsasFiltradas.length < 2) {
      falsasFiltradas = [...objActual.falsos].sort(() => Math.random() - 0.5);
    }
    let falsasMezcladas = falsasFiltradas.sort(() => Math.random() - 0.5).slice(0, 2);
    let opciones = [objActual.objeto, ...falsasMezcladas];
    opciones.sort(() => Math.random() - 0.5);

    opciones.forEach(op => {
      const btn = document.createElement('button');
      btn.innerHTML = `<span style="font-size: 5rem;">${op.emoji}</span>`;
      btn.style.cssText = `background: white; border: 4px solid #ccc; border-radius: 20px; padding: 10px; width: 140px; height: 140px; cursor: pointer; transition: transform 0.2s; box-shadow: 0 6px 15px rgba(0,0,0,0.1);`;
      btn.onmouseenter = () => btn.style.transform = 'scale(1.1)';
      btn.onmouseleave = () => btn.style.transform = 'scale(1)';
      
      btn.onclick = () => {
        if(op.nombre === objActual.objeto.nombre) {
          btn.style.borderColor = '#4CAF50'; btn.style.background = '#E8F5E9';
          document.getElementById('mensajeLetras').innerHTML = '<span style="color: #4CAF50;">¡Genial! 🎉</span>';
          hablarJuego(['¡Muy bien Vicente!', op.nombre, 'empieza con la letra', objActual.letra]);
          lanzarConfetiBasico();
          setTimeout(nuevaMisionLetras, 6500);
        } else {
          btn.style.borderColor = '#F44336';
          document.getElementById('mensajeLetras').innerHTML = `<span style="color: #F44336;">Casi... pero ese es un ${op.nombre}.</span>`;
          hablarJuego(['No Vicente, ese es un', op.nombre, 'y no empieza con la letra', objActual.letra, 'Intenta de nuevo.']);
          setTimeout(() => btn.style.borderColor = '#ccc', 2000);
        }
      };
      contenedorOpciones.appendChild(btn);
    });
    hablarJuego(['¿Qué animal empieza con la letra', objActual.letra]);
  }
  nuevaMisionLetras();
}

// ==========================================
// JUEGO 7: El Laberinto
// ==========================================
function iniciarLaberinto() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: clamp(1.65rem, 5vw, 2.5rem); color: #00BCD4; margin-bottom: 10px; text-align: center;">🧀 El Laberinto</h2>
    <p style="font-size: 1.05rem; color: #555; margin-bottom: 18px; text-align: center;">Usa los botones para guiar al ratoncito hasta el queso.</p>
    <div id="gridLaberinto" style="display: grid; grid-template-columns: repeat(5, 1fr); grid-template-rows: repeat(5, 1fr); width: min(100%, 300px); aspect-ratio: 1; box-sizing: border-box; gap: 2px; background: #ccc; border: 4px solid #00BCD4; border-radius: 10px; padding: 2px; margin: 0 auto 20px;"></div>
    <div style="display: grid; grid-template-columns: repeat(3, minmax(52px, 60px)); grid-template-rows: repeat(2, minmax(52px, 60px)); gap: 10px; align-items: center; justify-items: center; justify-content: center;">
      <div style="grid-column: 2; grid-row: 1;"><button onclick="moverLaberinto(0, -1)" style="font-size:2rem; width:100%; height:100%; border-radius:10px; background:#2196F3; color:white; border:none; cursor:pointer;">⬆️</button></div>
      <div style="grid-column: 1; grid-row: 2;"><button onclick="moverLaberinto(-1, 0)" style="font-size:2rem; width:100%; height:100%; border-radius:10px; background:#2196F3; color:white; border:none; cursor:pointer;">⬅️</button></div>
      <div style="grid-column: 2; grid-row: 2;"><button onclick="moverLaberinto(0, 1)" style="font-size:2rem; width:100%; height:100%; border-radius:10px; background:#2196F3; color:white; border:none; cursor:pointer;">⬇️</button></div>
      <div style="grid-column: 3; grid-row: 2;"><button onclick="moverLaberinto(1, 0)" style="font-size:2rem; width:100%; height:100%; border-radius:10px; background:#2196F3; color:white; border:none; cursor:pointer;">➡️</button></div>
    </div>
    <div id="mensajeLaberinto" style="margin-top: 20px; font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const mapas = [
    [[0, 0, 1, 0, 0],[1, 0, 1, 0, 1],[0, 0, 0, 0, 0],[0, 1, 1, 1, 0],[0, 0, 0, 1, 0]],
    [[0, 1, 0, 0, 0],[0, 1, 0, 1, 0],[0, 0, 0, 1, 0],[1, 1, 0, 1, 0],[0, 0, 0, 0, 0]]
  ];

  let mapaActual = mapas[Math.floor(Math.random() * mapas.length)];
  let posJugador = {x: 0, y: 0};
  let posMeta = {x: 4, y: 4};

  window.moverLaberinto = function(dx, dy) {
    let nx = posJugador.x + dx; let ny = posJugador.y + dy;
    if(nx >= 0 && nx < 5 && ny >= 0 && ny < 5) {
      if(mapaActual[ny][nx] !== 1) {
        posJugador.x = nx; posJugador.y = ny;
        dibujarLaberinto();
        if(posJugador.x === posMeta.x && posJugador.y === posMeta.y) {
          document.getElementById('mensajeLaberinto').innerHTML = '<span style="color: #4CAF50;">¡Ñam ñam! Qué rico queso. 🎉</span>';
          hablarJuego("¡Lo lograste Vicente! ¡El ratoncito comió su queso! ¡Eres un crack!");
          lanzarConfetiBasico();
          setTimeout(() => {
            mapaActual = mapas[Math.floor(Math.random() * mapas.length)];
            posJugador = {x: 0, y: 0};
            dibujarLaberinto();
            document.getElementById('mensajeLaberinto').innerHTML = '';
          }, 5500);
        }
      } else { hablarJuego("¡Auch Vicente! Ahí hay una pared, busca otro camino."); }
    }
  }

  function dibujarLaberinto() {
    const grid = document.getElementById('gridLaberinto');
    grid.innerHTML = '';
    for(let y=0; y<5; y++) {
      for(let x=0; x<5; x++) {
        const celda = document.createElement('div');
        celda.style.cssText = `width:100%; height:100%; display:flex; align-items:center; justify-content:center; font-size:clamp(1.35rem, 6vw, 2rem);`;
        if(mapaActual[y][x] === 1) {
          celda.style.background = '#795548'; celda.style.borderRadius = '5px';
        } else { celda.style.background = '#FFF8E1'; }
        if(x === posJugador.x && y === posJugador.y) celda.innerHTML = '🐭';
        else if(x === posMeta.x && y === posMeta.y) celda.innerHTML = '🧀';
        grid.appendChild(celda);
      }
    }
  }
  dibujarLaberinto();
  hablarJuego("Lleva al ratoncito hasta el queso moviendo las flechas.");
}

// ==========================================
// JUEGO 8: Completar la Sílaba
// ==========================================
function iniciarCompletarSilaba() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #E91E63; margin-bottom: 10px;">🔡 Completar la Sílaba</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 30px; text-align: center;">¿Qué sílaba falta para completar la palabra?</p>
    <div style="background: #FFF0F5; border: 3px dashed #E91E63; border-radius: 20px; padding: 20px 40px; margin-bottom: 30px; display: flex; align-items: center; justify-content: center; gap: 10px; min-width: 320px;">
      <div id="silabaImgCs" style="font-size: 5rem; margin-right: 20px;"></div>
      <div style="text-align:left;">
        <div id="palabraDisplay" style="font-size: 2.8rem; font-weight: 900; font-family: monospace; color: #333; letter-spacing: 4px;"></div>
        <div id="nombrePalabraCs" style="font-size: 1rem; color: #888; margin-top: 4px;"></div>
      </div>
    </div>
    <div id="opcionesCs" style="display: flex; gap: 15px; flex-wrap: wrap; justify-content: center; max-width: 600px; margin-bottom: 30px;"></div>
    <div id="mensajeCs" style="font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const banco = [
    { emoji:'🐶', nombre:'PERRO', silabas:['PE','RRO'], hueco:0 },
    { emoji:'🐱', nombre:'GATO', silabas:['GA','TO'], hueco:0 },
    { emoji:'🦁', nombre:'LEON', silabas:['LE','ON'], hueco:0 },
    { emoji:'🐘', nombre:'ELEFANTE', silabas:['E','LE','FAN','TE'], hueco:2 },
    { emoji:'🦋', nombre:'MARIPOSA', silabas:['MA','RI','PO','SA'], hueco:1 },
    { emoji:'🐠', nombre:'PESCADO', silabas:['PES','CA','DO'], hueco:1 },
    { emoji:'🦒', nombre:'JIRAFA', silabas:['JI','RA','FA'], hueco:0 },
    { emoji:'🐢', nombre:'TORTUGA', silabas:['TOR','TU','GA'], hueco:1 },
    { emoji:'🐍', nombre:'SERPIENTE', silabas:['SER','PIEN','TE'], hueco:1 },
    { emoji:'🦊', nombre:'ZORRO', silabas:['ZO','RRO'], hueco:0 },
    { emoji:'🐻', nombre:'OSO', silabas:['O','SO'], hueco:0 },
    { emoji:'🦅', nombre:'AGUILA', silabas:['A','GUI','LA'], hueco:1 },
    { emoji:'🐝', nombre:'ABEJA', silabas:['A','BE','JA'], hueco:1 },
    { emoji:'🦀', nombre:'CANGREJO', silabas:['CAN','GRE','JO'], hueco:1 },
    { emoji:'🐸', nombre:'RANA', silabas:['RA','NA'], hueco:0 },
    { emoji:'🌺', nombre:'FLOR', silabas:['FLOR'], hueco:0 },
    { emoji:'🍎', nombre:'MANZANA', silabas:['MAN','ZA','NA'], hueco:1 },
    { emoji:'🍌', nombre:'PLATANO', silabas:['PLA','TA','NO'], hueco:0 },
    { emoji:'🏠', nombre:'CASA', silabas:['CA','SA'], hueco:0 },
    { emoji:'📚', nombre:'LIBRO', silabas:['LI','BRO'], hueco:0 },
    { emoji:'✏️', nombre:'LAPIZ', silabas:['LA','PIZ'], hueco:1 },
    { emoji:'🚂', nombre:'TREN', silabas:['TREN'], hueco:0 },
    { emoji:'🚀', nombre:'COHETE', silabas:['CO','HE','TE'], hueco:1 },
    { emoji:'⭐', nombre:'ESTRELLA', silabas:['ES','TRE','LLA'], hueco:1 },
    { emoji:'🌙', nombre:'LUNA', silabas:['LU','NA'], hueco:0 },
    { emoji:'☀️', nombre:'SOL', silabas:['SOL'], hueco:0 },
    { emoji:'🦓', nombre:'CEBRA', silabas:['CE','BRA'], hueco:0 },
    { emoji:'🐊', nombre:'COCODRILO', silabas:['CO','CO','DRI','LO'], hueco:2 },
    { emoji:'🦔', nombre:'ERIZO', silabas:['E','RI','ZO'], hueco:1 },
    { emoji:'🐌', nombre:'CARACOL', silabas:['CA','RA','COL'], hueco:1 },
    { emoji:'🍓', nombre:'FRESA', silabas:['FRE','SA'], hueco:0 },
    { emoji:'🍉', nombre:'SANDIA', silabas:['SAN','DI','A'], hueco:0 },
    { emoji:'🎈', nombre:'GLOBO', silabas:['GLO','BO'], hueco:0 },
    { emoji:'🎂', nombre:'TORTA', silabas:['TOR','TA'], hueco:0 },
    { emoji:'🌈', nombre:'ARCOIRIS', silabas:['AR','CO','I','RIS'], hueco:1 },
    { emoji:'🐧', nombre:'PINGUINO', silabas:['PIN','GUI','NO'], hueco:1 },
    { emoji:'🦭', nombre:'FOCA', silabas:['FO','CA'], hueco:0 },
    { emoji:'🐋', nombre:'BALLENA', silabas:['BA','LLE','NA'], hueco:1 },
    { emoji:'🦈', nombre:'TIBURON', silabas:['TI','BU','RON'], hueco:1 },
    { emoji:'🦑', nombre:'CALAMAR', silabas:['CA','LA','MAR'], hueco:1 },
  ];

  const silabas_falsas_pool = ['MA','LE','CA','RO','BI','SU','TI','FU','PA','NI','DO','RA','SI','TO','MU','RE','LA','GO','PI','FE','KI','VE','NO','TE','MI','GU','LO','SA','RU','JA'];

  let objActual = null;

  function nuevaWordCs() {
    document.getElementById('mensajeCs').innerHTML = '';
    document.getElementById('opcionesCs').innerHTML = '';
    objActual = banco[Math.floor(Math.random() * banco.length)];
    const { emoji, nombre, silabas, hueco } = objActual;

    document.getElementById('silabaImgCs').textContent = emoji;

    // Construir display con hueco
    const partes = silabas.map((s, i) => i === hueco ? '___' : s);
    document.getElementById('palabraDisplay').textContent = partes.join('-');
    document.getElementById('nombrePalabraCs').textContent = nombre;

    // Opciones
    const correcta = silabas[hueco];
    let opciones = [correcta];
    const falsas = silabas_falsas_pool.filter(s => s !== correcta && !silabas.includes(s));
    while(opciones.length < 4) {
      const f = falsas[Math.floor(Math.random() * falsas.length)];
      if(!opciones.includes(f)) opciones.push(f);
    }
    opciones.sort(() => Math.random() - 0.5);

    const cont = document.getElementById('opcionesCs');
    opciones.forEach(op => {
      const btn = document.createElement('button');
      btn.textContent = op;
      btn.style.cssText = `background: white; border: 3px solid #E91E63; color: #E91E63; border-radius: 15px;
        font-size: 1.8rem; font-weight: 900; width: 90px; height: 70px; cursor: pointer;
        transition: all 0.2s; font-family: monospace; box-shadow: 0 4px 0 #C2185B;`;
      btn.onmouseenter = () => { btn.style.background = '#FCE4EC'; btn.style.transform = 'scale(1.1)'; };
      btn.onmouseleave = () => { btn.style.background = 'white'; btn.style.transform = 'scale(1)'; };
      btn.onclick = () => {
        if(op === correcta) {
          btn.style.background = '#4CAF50'; btn.style.borderColor = '#388E3C'; btn.style.color = 'white';
          // Mostrar palabra completa
          document.getElementById('palabraDisplay').textContent = silabas.join('-');
          document.getElementById('mensajeCs').innerHTML = '<span style="color:#4CAF50">¡Muy bien! 🎉</span>';
          hablarJuego(['¡Correcto Vicente!', 'La sílaba que faltaba es', correcta, 'y la palabra es', nombre]);
          lanzarConfetiBasico();
          setTimeout(nuevaWordCs, 5500);
        } else {
          btn.style.background = '#FFEBEE'; btn.style.borderColor = '#F44336'; btn.style.color = '#F44336';
          document.getElementById('mensajeCs').innerHTML = '<span style="color:#F44336">¡Esa no es! Intenta de nuevo 💪</span>';
          hablarJuego("No Vicente, esa sílaba no es la correcta. Mira bien la palabra y piénsalo.");
          setTimeout(() => { btn.style.background='white'; btn.style.borderColor='#E91E63'; btn.style.color='#E91E63'; document.getElementById('mensajeCs').innerHTML=''; }, 1200);
        }
      };
      cont.appendChild(btn);
    });
    hablarJuego(['¿Qué sílaba falta para completar la palabra', nombre]);
  }
  nuevaWordCs();
}

// ==========================================
// JUEGO 9: Contar Objetos
// ==========================================
function iniciarContarObjetos() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #FF5722; margin-bottom: 10px;">🔢 ¡Cuenta y Adivina!</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 20px; text-align: center;">Cuenta los objetos y elige el número correcto.</p>
    <div id="gridObjetos" style="display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; max-width: 500px; min-height: 160px; background: #FFF3E0; border-radius: 20px; padding: 20px; margin-bottom: 30px; border: 3px solid #FF9800;"></div>
    <div id="preguntaCo" style="font-size: 1.5rem; font-weight: bold; color: #333; margin-bottom: 20px;"></div>
    <div id="opcionesCo" style="display: flex; gap: 15px; justify-content: center; flex-wrap: wrap; max-width: 600px; margin-bottom: 20px;"></div>
    <div id="mensajeCo" style="font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const grupos = [
    // Grupo A, Grupo B, tipo de pregunta
    { emojiA:'🐶', emojiB:'🐱', tipo:'suma' },
    { emojiA:'🍎', emojiB:'🍌', tipo:'suma' },
    { emojiA:'🌟', emojiB:'🎈', tipo:'suma' },
    { emojiA:'🦋', emojiB:'🐝', tipo:'suma' },
    { emojiA:'🚂', emojiB:'🚀', tipo:'suma' },
    { emojiA:'🐧', emojiB:'🦅', tipo:'suma' },
    { emojiA:'🌺', emojiB:'🌻', tipo:'suma' },
    { emojiA:'🍓', emojiB:'🍇', tipo:'suma' },
    { emojiA:'🦕', emojiB:'🦖', tipo:'suma' },
    { emojiA:'⭐', emojiB:'🌙', tipo:'suma' },
  ];

  let cantA = 0, cantB = 0, correcto = 0;

  function nuevoRetoCo() {
    document.getElementById('mensajeCo').innerHTML = '';
    const grupo = grupos[Math.floor(Math.random() * grupos.length)];
    cantA = Math.floor(Math.random() * 6) + 1;
    cantB = Math.floor(Math.random() * 6) + 1;
    correcto = cantA + cantB;

    // Render objetos
    const grid = document.getElementById('gridObjetos');
    grid.innerHTML = '';
    for(let i=0; i<cantA; i++) {
      const span = document.createElement('span');
      span.style.cssText = 'font-size: 2.5rem; line-height:1; animation: aparecer 0.3s ease forwards;';
      span.style.animationDelay = (i * 0.08) + 's';
      span.textContent = grupo.emojiA;
      grid.appendChild(span);
    }
    const sep = document.createElement('div');
    sep.style.cssText = 'width:100%; height: 2px; background: #FFCC80; margin: 6px 0; flex: 0 0 100%;';
    grid.appendChild(sep);
    for(let i=0; i<cantB; i++) {
      const span = document.createElement('span');
      span.style.cssText = 'font-size: 2.5rem; line-height:1; animation: aparecer 0.3s ease forwards;';
      span.style.animationDelay = ((cantA + i) * 0.08) + 's';
      span.textContent = grupo.emojiB;
      grid.appendChild(span);
    }

    document.getElementById('preguntaCo').textContent = `¿Cuántos ${grupo.emojiA} y ${grupo.emojiB} hay en total?`;

    // Opciones
    const cont = document.getElementById('opcionesCo');
    cont.innerHTML = '';
    let ops = [correcto];
    while(ops.length < 4) {
      let r = Math.floor(Math.random() * 12) + 1;
      if(!ops.includes(r)) ops.push(r);
    }
    ops.sort(() => Math.random() - 0.5);

    ops.forEach(op => {
      const btn = document.createElement('button');
      btn.textContent = op;
      btn.style.cssText = `background: #FF5722; color: white; border: none; border-radius: 15px;
        font-size: 2rem; font-weight: bold; width: 80px; height: 80px; cursor: pointer;
        box-shadow: 0 6px 0 #BF360C; transition: transform 0.1s;`;
      btn.onmousedown = () => btn.style.transform = 'translateY(6px)';
      btn.onmouseup = () => btn.style.transform = 'translateY(0)';
      btn.onclick = () => {
        if(op === correcto) {
          document.getElementById('mensajeCo').innerHTML = '<span style="color:#4CAF50">¡Excelente! 🎉</span>';
          hablarJuego(['¡Muy bien Vicente!', cantA, 'más', cantB, 'es igual a', correcto]);
          lanzarConfetiBasico();
          setTimeout(nuevoRetoCo, 6000);
        } else {
          document.getElementById('mensajeCo').innerHTML = '<span style="color:#F44336">Vuelve a contar 🧐</span>';
          hablarJuego("No Vicente, vuelve a contar los objetos, uno por uno.");
        }
      };
      cont.appendChild(btn);
    });
    hablarJuego(`Cuenta todos los objetos. ¿Cuántos hay en total?`);
  }
  nuevoRetoCo();
}

// ==========================================
// JUEGO 10: Ordenar Sílabas
// ==========================================
function iniciarOrdenarSilabas() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #673AB7; margin-bottom: 10px;">📝 Ordenar Sílabas</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 20px; text-align: center;">Toca las sílabas en el orden correcto para formar la palabra.</p>
    <div id="emojiOs" style="font-size: 6rem; margin-bottom: 10px;"></div>
    <div id="pistaOs" style="font-size: 1.2rem; color: #888; margin-bottom: 25px;"></div>
    <div id="respuestaOs" style="display: flex; gap: 10px; justify-content: center; min-height: 70px; align-items: center; background: #EDE7F6; border-radius: 15px; padding: 10px 20px; min-width: 280px; margin-bottom: 20px; flex-wrap: wrap;"></div>
    <div id="silabasOs" style="display: flex; gap: 12px; justify-content: center; flex-wrap: wrap; max-width: 500px; margin-bottom: 20px;"></div>
    <div style="display: flex; gap: 15px; justify-content: center; margin-bottom: 20px;">
      <button onclick="borrarUltimaOs()" style="background: #FF9800; color:white; border:none; border-radius:12px; padding:10px 20px; font-size:1rem; font-weight:bold; cursor:pointer;">⬅ Borrar</button>
      <button onclick="borrarTodoOs()" style="background: #9E9E9E; color:white; border:none; border-radius:12px; padding:10px 20px; font-size:1rem; font-weight:bold; cursor:pointer;">🗑 Limpiar</button>
    </div>
    <div id="mensajeOs" style="font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const banco = [
    { emoji:'🐶', nombre:'PERRO', silabas:['PE','RRO'] },
    { emoji:'🐱', nombre:'GATO', silabas:['GA','TO'] },
    { emoji:'🦁', nombre:'LEON', silabas:['LE','ON'] },
    { emoji:'🐘', nombre:'ELEFANTE', silabas:['E','LE','FAN','TE'] },
    { emoji:'🦋', nombre:'MARIPOSA', silabas:['MA','RI','PO','SA'] },
    { emoji:'🦒', nombre:'JIRAFA', silabas:['JI','RA','FA'] },
    { emoji:'🐢', nombre:'TORTUGA', silabas:['TOR','TU','GA'] },
    { emoji:'🦊', nombre:'ZORRO', silabas:['ZO','RRO'] },
    { emoji:'🦅', nombre:'AGUILA', silabas:['A','GUI','LA'] },
    { emoji:'🐝', nombre:'ABEJA', silabas:['A','BE','JA'] },
    { emoji:'🐸', nombre:'RANA', silabas:['RA','NA'] },
    { emoji:'🍎', nombre:'MANZANA', silabas:['MAN','ZA','NA'] },
    { emoji:'🍌', nombre:'PLATANO', silabas:['PLA','TA','NO'] },
    { emoji:'🏠', nombre:'CASA', silabas:['CA','SA'] },
    { emoji:'📚', nombre:'LIBRO', silabas:['LI','BRO'] },
    { emoji:'🚀', nombre:'COHETE', silabas:['CO','HE','TE'] },
    { emoji:'⭐', nombre:'ESTRELLA', silabas:['ES','TRE','LLA'] },
    { emoji:'🌙', nombre:'LUNA', silabas:['LU','NA'] },
    { emoji:'🦓', nombre:'CEBRA', silabas:['CE','BRA'] },
    { emoji:'🐌', nombre:'CARACOL', silabas:['CA','RA','COL'] },
    { emoji:'🍓', nombre:'FRESA', silabas:['FRE','SA'] },
    { emoji:'🎈', nombre:'GLOBO', silabas:['GLO','BO'] },
    { emoji:'🐧', nombre:'PINGUINO', silabas:['PIN','GUI','NO'] },
    { emoji:'🦭', nombre:'FOCA', silabas:['FO','CA'] },
    { emoji:'🐋', nombre:'BALLENA', silabas:['BA','LLE','NA'] },
    { emoji:'🌺', nombre:'ORQUIDEA', silabas:['OR','QUI','DE','A'] },
    { emoji:'🦔', nombre:'ERIZO', silabas:['E','RI','ZO'] },
    { emoji:'🐊', nombre:'COCODRILO', silabas:['CO','CO','DRI','LO'] },
    { emoji:'🌈', nombre:'ARCOIRIS', silabas:['AR','CO','I','RIS'] },
    { emoji:'🎂', nombre:'TORTA', silabas:['TOR','TA'] },
  ];

  let objActual = null;
  let seleccionadas = [];
  let silabasDisp = [];

  window.borrarUltimaOs = function() {
    if(seleccionadas.length === 0) return;
    const last = seleccionadas.pop();
    // Restaurar botón
    document.querySelectorAll('.sil-btn-os').forEach(b => {
      if(b.textContent === last && b.disabled) { b.disabled = false; b.style.opacity = '1'; return; }
    });
    renderRespuestaOs();
  };
  window.borrarTodoOs = function() {
    seleccionadas = [];
    document.querySelectorAll('.sil-btn-os').forEach(b => { b.disabled = false; b.style.opacity = '1'; });
    renderRespuestaOs();
  };

  function renderRespuestaOs() {
    const cont = document.getElementById('respuestaOs');
    if(seleccionadas.length === 0) {
      cont.innerHTML = '<span style="color:#bbb; font-size:1.2rem;">Toca las sílabas de abajo 👇</span>';
      return;
    }
    cont.innerHTML = seleccionadas.map(s =>
      `<span style="background:#673AB7; color:white; padding:8px 16px; border-radius:10px; font-size:1.6rem; font-weight:900; font-family:monospace;">${s}</span>`
    ).join('');
    // Verificar
    if(seleccionadas.length === objActual.silabas.length) {
      setTimeout(() => verificarOrdenOs(), 300);
    }
  }

  function verificarOrdenOs() {
    const correcto = seleccionadas.join('') === objActual.silabas.join('');
    if(correcto) {
      document.getElementById('mensajeOs').innerHTML = '<span style="color:#4CAF50">¡Perfecto! 🎉</span>';
      hablarJuego(['¡Perfecto Vicente!', 'Ordenaste bien las sílabas. La palabra es', objActual.nombre]);
      lanzarConfetiBasico();
      setTimeout(nuevoReto, 5500);
    } else {
      document.getElementById('mensajeOs').innerHTML = '<span style="color:#F44336">Ese orden no es correcto, intenta de nuevo.</span>';
      hablarJuego("No Vicente, ese orden no es correcto. Borra y vuelve a intentarlo, tú puedes.");
      setTimeout(() => {
        borrarTodoOs();
        document.getElementById('mensajeOs').innerHTML = '';
      }, 2000);
    }
  }

  function nuevoReto() {
    document.getElementById('mensajeOs').innerHTML = '';
    seleccionadas = [];
    objActual = banco[Math.floor(Math.random() * banco.length)];
    document.getElementById('emojiOs').textContent = objActual.emoji;
    document.getElementById('pistaOs').textContent = `La palabra tiene ${objActual.silabas.length} sílabas`;

    // Barajar sílabas para mostrar
    silabasDisp = [...objActual.silabas].sort(() => Math.random() - 0.5);
    // Asegurarse que no queden en el mismo orden
    let intentos = 0;
    while(silabasDisp.join('') === objActual.silabas.join('') && intentos < 10) {
      silabasDisp.sort(() => Math.random() - 0.5);
      intentos++;
    }

    const cont = document.getElementById('silabasOs');
    cont.innerHTML = '';
    silabasDisp.forEach(s => {
      const btn = document.createElement('button');
      btn.className = 'sil-btn-os';
      btn.textContent = s;
      btn.style.cssText = `background: white; border: 3px solid #673AB7; color: #673AB7; border-radius:12px;
        font-size: 1.8rem; font-weight: 900; padding: 12px 20px; cursor: pointer; font-family: monospace;
        transition: all 0.2s; box-shadow: 0 4px 0 #512DA8;`;
      btn.onmouseenter = () => { if(!btn.disabled) btn.style.transform = 'scale(1.1)'; };
      btn.onmouseleave = () => { btn.style.transform = 'scale(1)'; };
      btn.onclick = () => {
        if(btn.disabled) return;
        seleccionadas.push(s);
        btn.disabled = true;
        btn.style.opacity = '0.35';
        document.getElementById('mensajeOs').innerHTML = '';
        renderRespuestaOs();
      };
      cont.appendChild(btn);
    });
    renderRespuestaOs();
    hablarJuego(`Ordena las sílabas para formar la palabra. La imagen te da una pista.`);
  }
  nuevoReto();
}

// ==========================================
// JUEGO 11: ¿Qué falta?
// ==========================================
function iniciarQueFalta() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #00897B; margin-bottom: 10px;">🔍 ¿Qué número falta?</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 30px; text-align: center;">Observa la secuencia y descubre qué número falta.</p>
    <div id="secuenciaQf" style="display: flex; gap: 12px; align-items: center; justify-content: center; flex-wrap: wrap; background: #E0F2F1; border-radius: 20px; padding: 25px; margin-bottom: 30px; min-height: 100px;"></div>
    <div id="opcionesQf" style="display: flex; gap: 15px; flex-wrap: wrap; justify-content: center; max-width: 600px; margin-bottom: 20px;"></div>
    <div id="mensajeQf" style="font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  function generarSecuencia() {
    document.getElementById('mensajeQf').innerHTML = '';
    const tipo = Math.random();
    let secuencia, correcto, hueco, paso;

    if(tipo < 0.4) {
      // Suma de 1 en 1
      paso = 1;
      const inicio = Math.floor(Math.random() * 15) + 1;
      secuencia = [inicio, inicio+1, inicio+2, inicio+3, inicio+4, inicio+5];
    } else if(tipo < 0.65) {
      // Suma de 2 en 2
      paso = 2;
      const inicio = Math.floor(Math.random() * 2) * 2; // par o impar
      secuencia = [inicio, inicio+2, inicio+4, inicio+6, inicio+8, inicio+10];
    } else if(tipo < 0.8) {
      // Suma de 5 en 5
      paso = 5;
      const inicio = Math.floor(Math.random() * 4) * 5;
      secuencia = [inicio, inicio+5, inicio+10, inicio+15, inicio+20, inicio+25];
    } else if(tipo < 0.9) {
      // Suma de 10 en 10
      paso = 10;
      secuencia = [10, 20, 30, 40, 50, 60];
      const startIdx = Math.floor(Math.random() * 4);
      secuencia = secuencia.slice(startIdx, startIdx + 5);
    } else {
      // Cuenta regresiva
      paso = -1;
      const inicio = Math.floor(Math.random() * 10) + 10;
      secuencia = [inicio, inicio-1, inicio-2, inicio-3, inicio-4, inicio-5];
    }

    // Elegir hueco al azar (no primero ni último)
    hueco = Math.floor(Math.random() * (secuencia.length - 2)) + 1;
    correcto = secuencia[hueco];

    // Render secuencia
    const cont = document.getElementById('secuenciaQf');
    cont.innerHTML = '';
    secuencia.forEach((n, i) => {
      if(i > 0) {
        const arr = document.createElement('span');
        arr.textContent = '→';
        arr.style.cssText = 'font-size: 1.5rem; color: #00897B;';
        cont.appendChild(arr);
      }
      const box = document.createElement('div');
      box.style.cssText = `min-width: 60px; height: 60px; border-radius: 12px; display:flex; align-items:center; justify-content:center;
        font-size: 1.6rem; font-weight: 900; font-family: monospace;
        ${i === hueco ? 'background:#004D40; color:white; border: 3px dashed #80CBC4; font-size:2rem;' : 'background:white; color:#00897B; box-shadow: 0 3px 8px rgba(0,0,0,0.1);'}`;
      box.textContent = i === hueco ? '?' : n;
      cont.appendChild(box);
    });

    // Opciones
    const contOp = document.getElementById('opcionesQf');
    contOp.innerHTML = '';
    let ops = [correcto];
    while(ops.length < 4) {
      const delta = (Math.random() > 0.5 ? 1 : -1) * (Math.floor(Math.random() * 3) + 1);
      const val = correcto + delta;
      if(val > 0 && !ops.includes(val)) ops.push(val);
    }
    ops.sort(() => Math.random() - 0.5);

    ops.forEach(op => {
      const btn = document.createElement('button');
      btn.textContent = op;
      btn.style.cssText = `background: #00897B; color: white; border: none; border-radius: 15px;
        font-size: 2rem; font-weight: bold; width: 90px; height: 80px;
        cursor: pointer; box-shadow: 0 6px 0 #00695C; transition: transform 0.1s; font-family: monospace;`;
      btn.onmousedown = () => btn.style.transform = 'translateY(6px)';
      btn.onmouseup = () => btn.style.transform = 'translateY(0)';
      btn.onclick = () => {
        if(op === correcto) {
          document.getElementById('mensajeQf').innerHTML = '<span style="color:#4CAF50">¡Correcto! 🎉</span>';
          hablarJuego(['¡Muy bien Vicente!', 'El número que faltaba era el', correcto]);
          lanzarConfetiBasico();
          setTimeout(generarSecuencia, 5500);
        } else {
          btn.style.background = '#D32F2F';
          document.getElementById('mensajeQf').innerHTML = '<span style="color:#F44336">¡Casi! Mira bien el patrón.</span>';
          hablarJuego(`No Vicente, ese no es. Fíjate cuánto aumenta o disminuye cada número.`);
          setTimeout(() => { btn.style.background = '#00897B'; document.getElementById('mensajeQf').innerHTML=''; }, 1500);
        }
      };
      contOp.appendChild(btn);
    });
    hablarJuego(`¿Qué número falta en la secuencia?`);
  }
  generarSecuencia();
}

// ==========================================
// JUEGO 12: Mayúsculas y Minúsculas
// ==========================================
function iniciarMayusMin() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #1565C0; margin-bottom: 10px;">🔤 Mayúscula y Minúscula</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 20px; text-align: center;">Une cada letra GRANDE con su letra pequeña.</p>
    <div id="tableroMm" style="display: flex; gap: 40px; justify-content: center; align-items: flex-start; flex-wrap: wrap; max-width: 600px; margin-bottom: 30px;"></div>
    <div id="mensajeMm" style="font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
    <div id="progresomm" style="font-size: 1.1rem; color: #555; margin-top: 10px;"></div>
  `;

  const letras = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z'];
  let selMayus = null, selMinus = null, encontradas = 0, totalRonda = 6;

  function nuevaRondaMm() {
    selMayus = null; selMinus = null; encontradas = 0;
    document.getElementById('mensajeMm').innerHTML = '';
    document.getElementById('progresomm').textContent = `Parejas encontradas: 0 / ${totalRonda}`;

    const elegidas = letras.sort(() => Math.random() - 0.5).slice(0, totalRonda);
    const mayusBara = [...elegidas].sort(() => Math.random() - 0.5);
    const minusBara = [...elegidas].map(l => l.toLowerCase()).sort(() => Math.random() - 0.5);

    const tablero = document.getElementById('tableroMm');
    tablero.innerHTML = `
      <div>
        <p style="font-weight:bold; color:#1565C0; margin-bottom:15px; font-size:1.1rem;">🔠 Mayúsculas</p>
        <div id="colMayus" style="display:flex; flex-direction:column; gap:12px;"></div>
      </div>
      <div>
        <p style="font-weight:bold; color:#E91E63; margin-bottom:15px; font-size:1.1rem;">🔡 Minúsculas</p>
        <div id="colMinus" style="display:flex; flex-direction:column; gap:12px;"></div>
      </div>
    `;

    mayusBara.forEach(l => {
      const btn = document.createElement('button');
      btn.textContent = l;
      btn.dataset.letra = l;
      btn.dataset.tipo = 'mayus';
      btn.style.cssText = `background: white; border: 3px solid #1565C0; color: #1565C0; border-radius: 12px;
        font-size: 2rem; font-weight: 900; width: 70px; height: 70px; cursor: pointer;
        font-family: monospace; transition: all 0.2s; box-shadow: 0 4px 0 #0D47A1;`;
      btn.onclick = () => seleccionarMm(btn);
      document.getElementById('colMayus').appendChild(btn);
    });

    minusBara.forEach(l => {
      const btn = document.createElement('button');
      btn.textContent = l;
      btn.dataset.letra = l.toUpperCase();
      btn.dataset.tipo = 'minus';
      btn.style.cssText = `background: white; border: 3px solid #E91E63; color: #E91E63; border-radius: 12px;
        font-size: 2rem; font-weight: 900; width: 70px; height: 70px; cursor: pointer;
        font-family: monospace; transition: all 0.2s; box-shadow: 0 4px 0 #AD1457;`;
      btn.onclick = () => seleccionarMm(btn);
      document.getElementById('colMinus').appendChild(btn);
    });

    hablarJuego(`Une cada letra grande con su letra pequeña correspondiente.`);
  }

  function seleccionarMm(btn) {
    if(btn.disabled) return;
    hablarJuego(btn.textContent);

    if(btn.dataset.tipo === 'mayus') {
      if(selMayus) { selMayus.style.background = 'white'; }
      selMayus = btn;
      btn.style.background = '#BBDEFB';
    } else {
      if(selMinus) { selMinus.style.background = 'white'; }
      selMinus = btn;
      btn.style.background = '#FCE4EC';
    }

    if(selMayus && selMinus) {
      if(selMayus.dataset.letra === selMinus.dataset.letra) {
        // ¡Correcto!
        selMayus.style.background = '#4CAF50'; selMayus.style.borderColor='#388E3C'; selMayus.style.color='white'; selMayus.disabled=true;
        selMinus.style.background = '#4CAF50'; selMinus.style.borderColor='#388E3C'; selMinus.style.color='white'; selMinus.disabled=true;
        encontradas++;
        document.getElementById('progresomm').textContent = `Parejas encontradas: ${encontradas} / ${totalRonda}`;
        document.getElementById('mensajeMm').innerHTML = `<span style="color:#4CAF50">¡Genial! 🎉 ${selMayus.dataset.letra} - ${selMinus.textContent}</span>`;
        hablarJuego(['¡Muy bien Vicente!', 'La letra', selMayus.dataset.letra, 'mayúscula y', selMinus.textContent, 'minúscula son la misma letra.']);
        selMayus = null; selMinus = null;
        if(encontradas === totalRonda) {
          lanzarConfetiBasico();
          hablarJuego("¡Fantástico Vicente! Encontraste todas las parejas de letras. ¡Eres muy inteligente!");
          setTimeout(nuevaRondaMm, 4000);
        }
      } else {
        selMayus.style.background = '#FFEBEE'; selMayus.style.borderColor = '#F44336';
        selMinus.style.background = '#FFEBEE'; selMinus.style.borderColor = '#F44336';
        document.getElementById('mensajeMm').innerHTML = '<span style="color:#F44336">Esas no hacen pareja. Intenta de nuevo.</span>';
        hablarJuego("No Vicente, esas letras no hacen pareja. Piénsalo bien e intenta de nuevo.");
        setTimeout(() => {
          if(selMayus) { selMayus.style.background='white'; selMayus.style.borderColor='#1565C0'; }
          if(selMinus) { selMinus.style.background='white'; selMinus.style.borderColor='#E91E63'; }
          selMayus = null; selMinus = null;
          document.getElementById('mensajeMm').innerHTML = '';
        }, 1500);
      }
    }
  }
  nuevaRondaMm();
}

// ==========================================
// JUEGO 13: Mayor o Menor
// ==========================================
function iniciarMayorMenor() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #F57F17; margin-bottom: 10px;">⚖️ Mayor o Menor</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 30px; text-align: center;">¿Qué símbolo va entre los dos números?</p>

    <div style="display: flex; gap: 30px; align-items: center; justify-content: center; margin-bottom: 35px; flex-wrap: wrap;">
      <div id="numIzqMm" style="width: 140px; height: 140px; background: linear-gradient(135deg,#FF9800,#FFC107); border-radius: 24px;
        display: flex; align-items: center; justify-content: center; font-size: 4rem; font-weight: 900;
        color: white; box-shadow: 0 8px 0 #E65100; font-family: monospace;"></div>

      <div style="display: flex; flex-direction: column; gap: 12px; align-items: center;">
        <button id="btnMayor" onclick="elegirSimbolo('>')"
          style="width: 80px; height: 60px; font-size: 2.2rem; font-weight: 900; border: none;
          background: #FF5722; color: white; border-radius: 15px; cursor: pointer;
          box-shadow: 0 5px 0 #BF360C; transition: transform 0.1s;">›</button>
        <button id="btnIgual" onclick="elegirSimbolo('=')"
          style="width: 80px; height: 60px; font-size: 2.2rem; font-weight: 900; border: none;
          background: #9C27B0; color: white; border-radius: 15px; cursor: pointer;
          box-shadow: 0 5px 0 #6A1B9A; transition: transform 0.1s;">=</button>
        <button id="btnMenor" onclick="elegirSimbolo('<')"
          style="width: 80px; height: 60px; font-size: 2.2rem; font-weight: 900; border: none;
          background: #2196F3; color: white; border-radius: 15px; cursor: pointer;
          box-shadow: 0 5px 0 #1565C0; transition: transform 0.1s;">‹</button>
      </div>

      <div id="numDerMm" style="width: 140px; height: 140px; background: linear-gradient(135deg,#4CAF50,#8BC34A); border-radius: 24px;
        display: flex; align-items: center; justify-content: center; font-size: 4rem; font-weight: 900;
        color: white; box-shadow: 0 8px 0 #2E7D32; font-family: monospace;"></div>
    </div>

    <div id="simboloResultMm" style="font-size: 2rem; font-weight: 900; min-height: 50px; font-family: monospace; color: #333;"></div>
    <div id="mensajeMayor" style="font-size: 1.8rem; font-weight: bold; min-height: 40px; margin-top: 10px;"></div>
    <div id="rachaM" style="font-size: 1rem; color: #888; margin-top: 10px;"></div>
  `;

  let numA = 0, numB = 0, simboloCorrecto = '', racha = 0;

  function nuevoPar() {
    document.getElementById('mensajeMayor').innerHTML = '';
    document.getElementById('simboloResultMm').innerHTML = '';
    ['btnMayor','btnIgual','btnMenor'].forEach(id => {
      const b = document.getElementById(id);
      b.disabled = false;
      b.style.opacity = '1';
      b.style.transform = 'translateY(0)';
    });

    // Dificultad progresiva según racha
    let max = racha < 5 ? 10 : racha < 10 ? 20 : 50;
    numA = Math.floor(Math.random() * max) + 1;
    // 20% de probabilidad de iguales
    if (Math.random() < 0.2) {
      numB = numA;
    } else {
      numB = Math.floor(Math.random() * max) + 1;
    }

    simboloCorrecto = numA > numB ? '>' : numA < numB ? '<' : '=';

    document.getElementById('numIzqMm').textContent = numA;
    document.getElementById('numDerMm').textContent = numB;
    document.getElementById('rachaM').textContent = `🔥 Racha: ${racha}`;
    hablarJuego([numA, 'es mayor que', 'menor que', 'igual a', numB]);
  }

  window.elegirSimbolo = function(sim) {
    ['btnMayor','btnIgual','btnMenor'].forEach(id => {
      document.getElementById(id).disabled = true;
      document.getElementById(id).style.opacity = '0.5';
    });

    const simboloNombre = sim === '>' ? 'mayor que' : sim === '<' ? 'menor que' : 'igual a';
    document.getElementById('simboloResultMm').textContent = `${numA}  ${sim}  ${numB}`;

    if (sim === simboloCorrecto) {
      racha++;
      document.getElementById('mensajeMayor').innerHTML = '<span style="color:#4CAF50">¡Correcto! 🎉</span>';
      hablarJuego(['¡Muy bien Vicente!', numA, 'es ' + simboloNombre, numB]);
      lanzarConfetiBasico();
      setTimeout(nuevoPar, 4500);
    } else {
      racha = 0;
      const corrNombre = simboloCorrecto === '>' ? 'mayor que' : simboloCorrecto === '<' ? 'menor que' : 'igual a';
      document.getElementById('mensajeMayor').innerHTML = '<span style="color:#F44336">Casi, inténtalo de nuevo 💪</span>';
      hablarJuego(['No Vicente,', numA, 'es ' + corrNombre, numB, '¡Mira bien los números!']);
      setTimeout(nuevoPar, 4000);
    }
    document.getElementById('rachaM').textContent = `🔥 Racha: ${racha}`;
  };

  nuevoPar();
}

// ==========================================
// JUEGO 14: El Intruso
// ==========================================
function iniciarElIntruso() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #6D4C41; margin-bottom: 10px;">🧩 El Intruso</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 20px; text-align: center;">¡Encuentra el que NO pertenece al grupo!</p>
    <div id="categoriaIntr" style="font-size: 1.1rem; font-weight: bold; color: #6D4C41; background: #EFEBE9; padding: 8px 20px; border-radius: 20px; margin-bottom: 25px; display: inline-block;"></div>
    <div id="opcionesIntr" style="display: flex; gap: 20px; justify-content: center; flex-wrap: wrap; max-width: 700px; margin-bottom: 25px;"></div>
    <div id="mensajeIntr" style="font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const grupos = [
    { categoria:'🐾 Animales de la granja', items:['🐄 Vaca','🐷 Cerdo','🐔 Gallina','🦁 León'], intruso:3 },
    { categoria:'🌊 Animales marinos', items:['🐬 Delfín','🦈 Tiburón','🐙 Pulpo','🐘 Elefante'], intruso:3 },
    { categoria:'🦋 Insectos', items:['🐝 Abeja','🦋 Mariposa','🐜 Hormiga','🐶 Perro'], intruso:3 },
    { categoria:'🍎 Frutas', items:['🍎 Manzana','🍌 Plátano','🍓 Fresa','🥕 Zanahoria'], intruso:3 },
    { categoria:'🌿 Verduras', items:['🥕 Zanahoria','🥦 Brócoli','🍅 Tomate','🍌 Plátano'], intruso:3 },
    { categoria:'✏️ Útiles escolares', items:['✏️ Lápiz','📏 Regla','📚 Libro','🐱 Gato'], intruso:3 },
    { categoria:'🚗 Medios de transporte', items:['🚗 Auto','🚂 Tren','✈️ Avión','🌳 Árbol'], intruso:3 },
    { categoria:'🎸 Instrumentos musicales', items:['🎸 Guitarra','🥁 Tambor','🎹 Piano','🐸 Rana'], intruso:3 },
    { categoria:'👗 Ropa', items:['👗 Vestido','👕 Camiseta','👟 Zapatilla','🍕 Pizza'], intruso:3 },
    { categoria:'🏠 Partes de la casa', items:['🚪 Puerta','🪟 Ventana','🛋️ Sofá','🐦 Pájaro'], intruso:3 },
    { categoria:'🌡️ Cosas del clima', items:['☀️ Sol','🌧️ Lluvia','❄️ Nieve','🎂 Torta'], intruso:3 },
    { categoria:'🦕 Dinosaurios', items:['🦕 Saurópodo','🦖 T-Rex','🐊 Cocodrilo','🐕 Perro'], intruso:3 },
    { categoria:'🌺 Colores cálidos', items:['🔴 Rojo','🟠 Naranja','🟡 Amarillo','🔵 Azul'], intruso:3 },
    { categoria:'🔢 Números pares', items:['2️⃣ Dos','4️⃣ Cuatro','6️⃣ Seis','7️⃣ Siete'], intruso:3 },
    { categoria:'🔢 Números impares', items:['1️⃣ Uno','3️⃣ Tres','5️⃣ Cinco','8️⃣ Ocho'], intruso:3 },
    { categoria:'🐦 Aves', items:['🦅 Águila','🐧 Pingüino','🦜 Loro','🐠 Pez'], intruso:3 },
    { categoria:'🌲 Cosas del bosque', items:['🌲 Pino','🍄 Hongo','🦋 Mariposa','🚀 Cohete'], intruso:3 },
    { categoria:'🎮 Juguetes', items:['🧸 Osito','🎮 Videojuego','🎲 Dado','🥗 Ensalada'], intruso:3 },
    { categoria:'🌙 Cosas de la noche', items:['🌙 Luna','⭐ Estrella','🦉 Búho','☀️ Sol'], intruso:3 },
    { categoria:'🏋️ Deportes', items:['⚽ Fútbol','🏀 Básquet','🎾 Tenis','🍔 Hamburguesa'], intruso:3 },
    { categoria:'🧁 Postres y dulces', items:['🍰 Torta','🍦 Helado','🍫 Chocolate','🥑 Palta'], intruso:3 },
    { categoria:'💧 Líquidos', items:['💧 Agua','🥛 Leche','🧃 Jugo','🍞 Pan'], intruso:3 },
    { categoria:'🌡️ Cosas frías', items:['🧊 Hielo','❄️ Nieve','🍦 Helado','🌶️ Ají'], intruso:3 },
    { categoria:'🐠 Animales que nadan', items:['🐟 Pez','🐬 Delfín','🦆 Pato','🐍 Serpiente'], intruso:3 },
    { categoria:'🏔️ Cosas de la montaña', items:['🏔️ Montaña','🌨️ Nieve','🐻 Oso','🌴 Palmera'], intruso:3 },
  ];

  let actual = null;

  function nuevoIntruso() {
    document.getElementById('mensajeIntr').innerHTML = '';
    actual = grupos[Math.floor(Math.random() * grupos.length)];

    // Barajar manteniendo track del intruso
    const indexed = actual.items.map((item, i) => ({ item, esIntruso: i === actual.intruso }));
    indexed.sort(() => Math.random() - 0.5);

    document.getElementById('categoriaIntr').textContent = actual.categoria;

    const cont = document.getElementById('opcionesIntr');
    cont.innerHTML = '';
    indexed.forEach(({ item, esIntruso }) => {
      const [emoji, ...palabras] = item.split(' ');
      const nombre = palabras.join(' ');
      const btn = document.createElement('button');
      btn.innerHTML = `<span style="font-size:4rem;display:block;margin-bottom:8px;">${emoji}</span><span style="font-size:1rem;font-weight:700;">${nombre}</span>`;
      btn.style.cssText = `background: white; border: 3px solid #BCAAA4; border-radius: 20px;
        padding: 20px 16px; width: 145px; min-height: 140px; cursor: pointer;
        transition: all 0.25s; box-shadow: 0 5px 15px rgba(0,0,0,0.1);`;
      btn.onmouseenter = () => { btn.style.transform = 'scale(1.08)'; btn.style.borderColor = '#6D4C41'; };
      btn.onmouseleave = () => { btn.style.transform = 'scale(1)'; btn.style.borderColor = '#BCAAA4'; };
      btn.onclick = () => {
        cont.querySelectorAll('button').forEach(b => { b.disabled = true; });
        if (esIntruso) {
          btn.style.background = '#E8F5E9'; btn.style.borderColor = '#4CAF50';
          document.getElementById('mensajeIntr').innerHTML = '<span style="color:#4CAF50">¡Encontraste al intruso! 🎉</span>';
          hablarJuego(['¡Muy bien Vicente!', nombre, 'no pertenece al grupo.']);
          lanzarConfetiBasico();
          setTimeout(nuevoIntruso, 5000);
        } else {
          btn.style.background = '#FFEBEE'; btn.style.borderColor = '#F44336';
          // Mostrar el intruso correcto
          document.getElementById('mensajeIntr').innerHTML = '<span style="color:#F44336">¡Ese sí pertenece! Busca el que no encaja.</span>';
          hablarJuego(['No Vicente,', nombre, 'sí pertenece al grupo. El intruso es otro. ¡Mira bien!']);
          cont.querySelectorAll('button').forEach(b => { b.disabled = false; });
          btn.disabled = true; btn.style.opacity = '0.5';
        }
      };
      cont.appendChild(btn);
    });
    const [emoji] = actual.categoria.split(' ');
    hablarJuego(['Uno de estos no pertenece al grupo de', actual.categoria.replace(/[^\w\s]/g,'').trim(), '¿Cuál es el intruso, Vicente?']);
  }
  nuevoIntruso();
}

// ==========================================
// JUEGO 15: Adivina la Vocal
// ==========================================
function iniciarAdivinaVocal() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #7B1FA2; margin-bottom: 10px;">🗣️ Adivina la Vocal</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 25px; text-align: center;">¿Qué vocal falta en la palabra?</p>

    <div id="imgVocal" style="font-size: 7rem; margin-bottom: 10px; filter: drop-shadow(0 8px 15px rgba(0,0,0,0.1));"></div>
    <div id="palabraVocal" style="font-size: 3.2rem; font-weight: 900; font-family: monospace; letter-spacing: 8px;
      color: #333; background: #F3E5F5; padding: 16px 32px; border-radius: 20px;
      border: 3px dashed #7B1FA2; margin-bottom: 25px; min-width: 200px; text-align: center;"></div>

    <div style="display: flex; gap: 14px; justify-content: center; margin-bottom: 25px;">
      <button onclick="elegirVocal('A')" style="width:70px;height:70px;font-size:2rem;font-weight:900;
        background:#E91E63;color:white;border:none;border-radius:15px;cursor:pointer;
        box-shadow:0 5px 0 #AD1457;font-family:monospace;transition:transform 0.1s;">A</button>
      <button onclick="elegirVocal('E')" style="width:70px;height:70px;font-size:2rem;font-weight:900;
        background:#FF9800;color:white;border:none;border-radius:15px;cursor:pointer;
        box-shadow:0 5px 0 #E65100;font-family:monospace;transition:transform 0.1s;">E</button>
      <button onclick="elegirVocal('I')" style="width:70px;height:70px;font-size:2rem;font-weight:900;
        background:#4CAF50;color:white;border:none;border-radius:15px;cursor:pointer;
        box-shadow:0 5px 0 #2E7D32;font-family:monospace;transition:transform 0.1s;">I</button>
      <button onclick="elegirVocal('O')" style="width:70px;height:70px;font-size:2rem;font-weight:900;
        background:#2196F3;color:white;border:none;border-radius:15px;cursor:pointer;
        box-shadow:0 5px 0 #1565C0;font-family:monospace;transition:transform 0.1s;">O</button>
      <button onclick="elegirVocal('U')" style="width:70px;height:70px;font-size:2rem;font-weight:900;
        background:#9C27B0;color:white;border:none;border-radius:15px;cursor:pointer;
        box-shadow:0 5px 0 #6A1B9A;font-family:monospace;transition:transform 0.1s;">U</button>
    </div>

    <div id="mensajeVocal" style="font-size: 1.8rem; font-weight: bold; min-height: 40px;"></div>
  `;

  const banco = [
    // formato: { emoji, display (con _ para hueco), vocal correcta, nombre completo }
    { emoji:'🐶', display:'P_RRO', vocal:'E', nombre:'PERRO' },
    { emoji:'🐱', display:'G_TO', vocal:'A', nombre:'GATO' },
    { emoji:'🦁', display:'L_ON', vocal:'E', nombre:'LEON' },
    { emoji:'🐘', display:'_LEFANTE', vocal:'E', nombre:'ELEFANTE' },
    { emoji:'🦋', display:'MARIP_SA', vocal:'O', nombre:'MARIPOSA' },
    { emoji:'🦒', display:'JIR_FA', vocal:'A', nombre:'JIRAFA' },
    { emoji:'🐢', display:'TORT_GA', vocal:'U', nombre:'TORTUGA' },
    { emoji:'🦊', display:'Z_RRO', vocal:'O', nombre:'ZORRO' },
    { emoji:'🐸', display:'R_NA', vocal:'A', nombre:'RANA' },
    { emoji:'🐍', display:'S_RPIENTE', vocal:'E', nombre:'SERPIENTE' },
    { emoji:'🦅', display:'_GUILA', vocal:'A', nombre:'AGUILA' },
    { emoji:'🐝', display:'AB_JA', vocal:'E', nombre:'ABEJA' },
    { emoji:'🦓', display:'C_BRA', vocal:'E', nombre:'CEBRA' },
    { emoji:'🐌', display:'CARAC_L', vocal:'O', nombre:'CARACOL' },
    { emoji:'🐧', display:'PING_INO', vocal:'U', nombre:'PINGUINO' },
    { emoji:'🦭', display:'F_CA', vocal:'O', nombre:'FOCA' },
    { emoji:'🐋', display:'BALL_NA', vocal:'E', nombre:'BALLENA' },
    { emoji:'🦔', display:'_RIZO', vocal:'E', nombre:'ERIZO' },
    { emoji:'🦀', display:'CANGR_JO', vocal:'E', nombre:'CANGREJO' },
    { emoji:'🐊', display:'COC_DRILO', vocal:'O', nombre:'COCODRILO' },
    { emoji:'🍎', display:'MANZ_NA', vocal:'A', nombre:'MANZANA' },
    { emoji:'🍌', display:'PL_TANO', vocal:'A', nombre:'PLATANO' },
    { emoji:'🍓', display:'FR_SA', vocal:'E', nombre:'FRESA' },
    { emoji:'🍉', display:'S_NDIA', vocal:'A', nombre:'SANDIA' },
    { emoji:'🍇', display:'_VA', vocal:'U', nombre:'UVA' },
    { emoji:'🍋', display:'L_MON', vocal:'I', nombre:'LIMON' },
    { emoji:'🍑', display:'D_RAZNО', vocal:'U', nombre:'DURAZNO' },
    { emoji:'🥝', display:'K_WI', vocal:'I', nombre:'KIWI' },
    { emoji:'🏠', display:'C_SA', vocal:'A', nombre:'CASA' },
    { emoji:'📚', display:'L_BRO', vocal:'I', nombre:'LIBRO' },
    { emoji:'✏️', display:'L_PIZ', vocal:'A', nombre:'LAPIZ' },
    { emoji:'🚀', display:'C_HETE', vocal:'O', nombre:'COHETE' },
    { emoji:'⭐', display:'_STRELLA', vocal:'E', nombre:'ESTRELLA' },
    { emoji:'🌙', display:'L_NA', vocal:'U', nombre:'LUNA' },
    { emoji:'🌈', display:'ARC__RIS', vocal:'O', nombre:'ARCOIRIS' },
    { emoji:'🎈', display:'GL_BO', vocal:'O', nombre:'GLOBO' },
    { emoji:'🎂', display:'T_RTA', vocal:'O', nombre:'TORTA' },
    { emoji:'🚂', display:'TR_N', vocal:'E', nombre:'TREN' },
    { emoji:'🛸', display:'_VNI', vocal:'O', nombre:'OVNI' },
    { emoji:'🦕', display:'DIN_SAURIO', vocal:'O', nombre:'DINOSAURIO' },
    { emoji:'🦖', display:'T_REX', vocal:'I', nombre:'TIRANOSAURIO' },
    { emoji:'🏔️', display:'M_NTANA', vocal:'O', nombre:'MONTANA' },
    { emoji:'🌺', display:'FL_R', vocal:'O', nombre:'FLOR' },
    { emoji:'🌳', display:'_RBOL', vocal:'A', nombre:'ARBOL' },
    { emoji:'🍄', display:'H_NGO', vocal:'O', nombre:'HONGO' },
  ];

  let actualVocal = null;
  let vocalesBtns = null;

  function nuevaPalabraVocal() {
    document.getElementById('mensajeVocal').innerHTML = '';
    actualVocal = banco[Math.floor(Math.random() * banco.length)];
    document.getElementById('imgVocal').textContent = actualVocal.emoji;
    document.getElementById('palabraVocal').textContent = actualVocal.display;

    // Habilitar todos los botones de vocal
    document.querySelectorAll('[onclick^="elegirVocal"]').forEach(b => {
      b.disabled = false;
      b.style.opacity = '1';
      b.style.transform = 'translateY(0)';
    });

    hablarJuego(['¿Qué vocal falta en la palabra', actualVocal.nombre]);
  }

  window.elegirVocal = function(vocal) {
    if (!actualVocal) return;
    const correcto = vocal === actualVocal.vocal;

    // Deshabilitar todos
    document.querySelectorAll('[onclick^="elegirVocal"]').forEach(b => {
      b.disabled = true;
      b.style.opacity = correcto ? '0.4' : '0.5';
    });

    if (correcto) {
      // Mostrar palabra completa
      document.getElementById('palabraVocal').textContent = actualVocal.nombre;
      document.getElementById('palabraVocal').style.background = '#E8F5E9';
      document.getElementById('palabraVocal').style.borderColor = '#4CAF50';
      document.getElementById('mensajeVocal').innerHTML = '<span style="color:#4CAF50">¡Correcto! 🎉</span>';
      hablarJuego(['¡Muy bien Vicente!', 'La vocal que faltaba era la', vocal, 'y la palabra es', actualVocal.nombre]);
      lanzarConfetiBasico();
      setTimeout(() => {
        document.getElementById('palabraVocal').style.background = '#F3E5F5';
        document.getElementById('palabraVocal').style.borderColor = '#7B1FA2';
        nuevaPalabraVocal();
      }, 5000);
    } else {
      document.getElementById('mensajeVocal').innerHTML = `<span style="color:#F44336">No Vicente, esa no es. ¡Sigue intentando! 💪</span>`;
      hablarJuego(['No Vicente,', 'la vocal', vocal, 'no va ahí. ¡Piensa bien y vuelve a intentarlo!']);
      // Re-habilitar solo los que no se han usado
      setTimeout(() => {
        document.querySelectorAll('[onclick^="elegirVocal"]').forEach(b => {
          const v = b.getAttribute('onclick').replace("elegirVocal('","").replace("')","");
          if (v !== vocal) { b.disabled = false; b.style.opacity = '1'; }
        });
        document.getElementById('mensajeVocal').innerHTML = '';
      }, 1400);
    }
  };

  nuevaPalabraVocal();
}
