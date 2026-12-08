import os

full_js = r"""// juegos.js - Controlador Principal de la Zona de Juegos

const juegosGrid = document.getElementById('juegosGrid');
const juegoActivoContainer = document.getElementById('juegoActivoContainer');
const juegoCanvas = document.getElementById('juegoCanvas');

let juegoNarradorActivo = null;

function hablarJuego(texto) {
  if ('speechSynthesis' in window) {
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(texto);
    
    const voices = window.speechSynthesis.getVoices();
    let preferredVoice = voices.find(v => v.name.includes('Mia') || v.name.includes('Helena') || v.name.includes('Laura'));
    if (!preferredVoice) preferredVoice = voices.find(v => v.lang.startsWith('es') && (v.name.includes('Female') || v.name.includes('Google español')));
    if (!preferredVoice) preferredVoice = voices.find(v => v.lang.startsWith('es'));
    
    if (preferredVoice) utterance.voice = preferredVoice;
    utterance.rate = 0.95;
    
    juegoNarradorActivo = utterance;
    window.speechSynthesis.speak(utterance);
  }
}

function detenerVozJuego() {
  if ('speechSynthesis' in window) {
    window.speechSynthesis.cancel();
  }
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
    default: juegoCanvas.innerHTML = '<h2>Juego no encontrado</h2>';
  }
}

function cerrarJuego() {
  detenerVozJuego();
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
    hablarJuego("Tu misión es: " + mision);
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
          hablarJuego(`¡Muy bien Vicente! ${dado1Valor} más ${dado2Valor} es igual a ${sumaCorrecta}.`);
          lanzarConfetiBasico();
          setTimeout(nuevoReto, 6500);
        } else {
          document.getElementById('mensajeDado').innerHTML = '<span style="color: #F44336;">Ups, intenta de nuevo.</span>';
          hablarJuego("Ese no es el número correcto, vuelve a contar los puntos.");
        }
      };
      contenedorOpciones.appendChild(btn);
    });
    
    hablarJuego(`¿Cuánto es ${dado1Valor} más ${dado2Valor}?`);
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
        hablarJuego("¡Súper bien!");
        seleccionIzq = null; seleccionDer = null;
        if(parejasEncontradas === 4) {
          lanzarConfetiBasico();
          hablarJuego("¡Excelente! Has encontrado todas las parejas.");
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
          hablarJuego("¡Muy bien! La respuesta correcta es " + adivinanzaActual.respuesta.split(' ')[1]);
          lanzarConfetiBasico();
          setTimeout(nuevaAdivinanza, 6500);
        } else {
          btn.style.borderColor = '#F44336';
          document.getElementById('mensajeAdivinanza').innerHTML = '<span style="color: #F44336;">Uy, intenta otra vez.</span>';
          hablarJuego("Ese no es. Intenta de nuevo.");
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
    { emoji: '🧲', nombre: 'Refrigerador', silabas: 5 }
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
          hablarJuego(`¡Sí! ${objActual.nombre} tiene ${i} sílabas.`);
          lanzarConfetiBasico();
          setTimeout(nuevaPalabraSilabas, 6000);
        } else {
          btn.style.background = '#F44336'; btn.style.borderColor = '#D32F2F'; btn.style.color = 'white';
          document.getElementById('mensajeSilaba').innerHTML = '<span style="color: #F44336;">Intenta contar de nuevo.</span>';
          hablarJuego("Esa no es la cantidad correcta, aplaude una vez por cada parte de la palabra.");
          setTimeout(() => { btn.style.background = 'white'; btn.style.borderColor = '#2196F3'; btn.style.color = 'black'; }, 1000);
        }
      };
      contenedorOpciones.appendChild(btn);
    }
    hablarJuego(`¿Cuántas sílabas tiene la palabra ${objActual.nombre}?`);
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
      hablarJuego("Letra " + objActual.letra);
    };

    let falsasMezcladas = [...objActual.falsos].sort(() => Math.random() - 0.5).slice(0, 2);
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
          hablarJuego(`¡Muy bien! ${op.nombre} empieza con la letra ${objActual.letra}.`);
          lanzarConfetiBasico();
          setTimeout(nuevaMisionLetras, 6500);
        } else {
          btn.style.borderColor = '#F44336';
          document.getElementById('mensajeLetras').innerHTML = `<span style="color: #F44336;">Casi... pero ese es un ${op.nombre}.</span>`;
          hablarJuego(`Ese es un ${op.nombre}, no empieza con la letra ${objActual.letra}.`);
          setTimeout(() => btn.style.borderColor = '#ccc', 2000);
        }
      };
      contenedorOpciones.appendChild(btn);
    });
    hablarJuego(`¿Qué animal empieza con la letra ${objActual.letra}?`);
  }
  nuevaMisionLetras();
}

// ==========================================
// JUEGO 7: El Laberinto
// ==========================================
function iniciarLaberinto() {
  juegoCanvas.innerHTML = `
    <h2 style="font-family: var(--font-titulo); font-size: 2.5rem; color: #00BCD4; margin-bottom: 10px;">🧀 El Laberinto</h2>
    <p style="font-size: 1.2rem; color: #555; margin-bottom: 20px; text-align: center;">Usa los botones para guiar al ratoncito hasta el queso.</p>
    <div id="gridLaberinto" style="display: grid; grid-template-columns: repeat(5, 60px); grid-template-rows: repeat(5, 60px); gap: 2px; background: #ccc; border: 4px solid #00BCD4; border-radius: 10px; padding: 2px; margin-bottom: 20px;"></div>
    <div style="display: grid; grid-template-columns: 60px 60px 60px; grid-template-rows: 60px 60px; gap: 10px; align-items: center; justify-items: center;">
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
          hablarJuego("¡Lo lograste! El ratoncito comió su queso.");
          lanzarConfetiBasico();
          setTimeout(() => {
            mapaActual = mapas[Math.floor(Math.random() * mapas.length)];
            posJugador = {x: 0, y: 0};
            dibujarLaberinto();
            document.getElementById('mensajeLaberinto').innerHTML = '';
          }, 5500);
        }
      } else { hablarJuego("¡Auch! Ahí hay una pared."); }
    }
  }

  function dibujarLaberinto() {
    const grid = document.getElementById('gridLaberinto');
    grid.innerHTML = '';
    for(let y=0; y<5; y++) {
      for(let x=0; x<5; x++) {
        const celda = document.createElement('div');
        celda.style.cssText = `width:60px; height:60px; display:flex; align-items:center; justify-content:center; font-size:2rem;`;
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
"""

with open('c:\\Users\\silva\\OneDrive\\Escritorio\\página-vicente\\juegos\\juegos.js', 'w', encoding='utf-8') as f:
    f.write(full_js)
