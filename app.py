import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Jogo da Cobrinha - Streamlit",
    page_icon="🐍",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.25rem;
            padding-bottom: 1.5rem;
            max-width: 780px;
        }
        h1 {
            text-align: center;
            margin-bottom: 0.25rem;
        }
        .subtitle {
            text-align: center;
            color: #4b5563;
            font-size: 0.95rem;
            margin-bottom: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🐍 Jogo da Cobrinha")
st.markdown(
    '<div class="subtitle">Use as setas do teclado, mova o mouse ou toque na tela para guiar a cobrinha</div>',
    unsafe_allow_html=True,
)

GAME_HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
  * {
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
  }
  body {
    margin: 0;
    padding: 0;
    background: transparent;
    font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    color: #0f172a;
  }
  .color-bar {
    width: 100%;
    max-width: 680px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    background: rgba(255, 255, 255, 0.9);
    border: 2px solid #86efac;
    border-radius: 14px;
    padding: 8px 14px;
    margin-bottom: 8px;
    box-shadow: 0 4px 12px rgba(5, 46, 22, 0.12);
    flex-wrap: wrap;
  }
  .color-title {
    font-size: 0.75rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #15803d;
  }
  .color-options {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }
  .color-btn {
    width: 26px;
    height: 26px;
    border-radius: 999px;
    border: 2px solid #ffffff;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.25);
    cursor: pointer;
    transition: transform 0.14s ease, box-shadow 0.14s ease;
    padding: 0;
  }
  .color-btn:hover {
    transform: scale(1.12);
  }
  .color-btn.active {
    transform: scale(1.18);
    box-shadow: 0 0 0 2.5px #052e16, 0 4px 10px rgba(15, 23, 42, 0.35);
  }
  .hud {
    width: 100%;
    max-width: 680px;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    background: linear-gradient(135deg, #ecfdf5 0%, #f0fdf4 50%, #dcfce7 100%);
    border: 2px solid #4ade80;
    border-radius: 16px;
    padding: 10px 12px;
    margin-bottom: 10px;
    box-shadow: 0 8px 20px rgba(5, 46, 22, 0.22);
  }
  .hud-card {
    background: rgba(255, 255, 255, 0.88);
    border: 1px solid #bbf7d0;
    border-radius: 12px;
    padding: 7px 12px;
    display: flex;
    flex-direction: column;
    box-shadow: 0 2px 6px rgba(21, 128, 61, 0.08);
  }
  .hud-card.center {
    align-items: center;
    text-align: center;
  }
  .hud-card.right {
    align-items: flex-end;
    text-align: right;
  }
  .hud-label {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #15803d;
    font-weight: 800;
  }
  .hud-value {
    font-size: 1.38rem;
    font-weight: 900;
    color: #052e16;
    line-height: 1.15;
    margin-top: 2px;
  }
  .hud-value.score-highlight {
    color: #16a34a;
  }
  .canvas-wrapper {
    position: relative;
    width: 100%;
    max-width: 680px;
    aspect-ratio: 1 / 1;
    border-radius: 18px;
    overflow: hidden;
    border: 3px solid #22c55e;
    box-shadow: 0 16px 34px rgba(5, 46, 22, 0.36);
    background: #14532d;
    touch-action: none;
  }
  canvas {
    width: 100%;
    height: 100%;
    display: block;
    cursor: crosshair;
  }
  .overlay {
    position: absolute;
    inset: 0;
    background: rgba(5, 46, 22, 0.88);
    backdrop-filter: blur(5px);
    display: none;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 24px;
    color: #f8fafc;
  }
  .overlay.visible {
    display: flex;
  }
  .game-over-title {
    font-size: 2rem;
    font-weight: 900;
    color: #fca5a5;
    margin: 0 0 8px 0;
    letter-spacing: 0.02em;
  }
  .final-score-box {
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 14px;
    padding: 14px 28px;
    margin: 12px 0 20px 0;
  }
  .final-score-label {
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #dcfce7;
  }
  .final-score-value {
    font-size: 2.4rem;
    font-weight: 900;
    color: #86efac;
    line-height: 1.1;
  }
  .restart-btn {
    background: #22c55e;
    color: #052e16;
    border: none;
    border-radius: 10px;
    padding: 12px 26px;
    font-size: 1rem;
    font-weight: 800;
    cursor: pointer;
    transition: transform 0.12s ease, background 0.15s ease;
    box-shadow: 0 4px 14px rgba(34, 197, 94, 0.35);
  }
  .restart-btn:hover {
    background: #4ade80;
    transform: translateY(-1px);
  }
  .restart-btn:active {
    transform: translateY(1px);
  }
</style>
</head>
<body>
  <div class="color-bar">
    <span class="color-title">🎨 Cor da Cobrinha</span>
    <div class="color-options" id="colorOptions">
      <button type="button" class="color-btn active" data-color="green" title="Verde" style="background: #22c55e;"></button>
      <button type="button" class="color-btn" data-color="blue" title="Azul" style="background: #3b82f6;"></button>
      <button type="button" class="color-btn" data-color="purple" title="Roxo" style="background: #a855f7;"></button>
      <button type="button" class="color-btn" data-color="orange" title="Laranja" style="background: #f97316;"></button>
      <button type="button" class="color-btn" data-color="pink" title="Rosa" style="background: #ec4899;"></button>
      <button type="button" class="color-btn" data-color="gold" title="Dourado" style="background: #eab308;"></button>
    </div>
  </div>

  <div class="hud">
    <div class="hud-card">
      <span class="hud-label">🏆 Placar</span>
      <span class="hud-value score-highlight" id="scoreDisplay">0</span>
    </div>
    <div class="hud-card center">
      <span class="hud-label">🍓 Comidas</span>
      <span class="hud-value" id="fruitNameDisplay">🍎🍌🍓</span>
    </div>
    <div class="hud-card right">
      <span class="hud-label">⚡ Velocidade</span>
      <span class="hud-value" id="speedDisplay">1.0x</span>
    </div>
  </div>

  <div class="canvas-wrapper">
    <canvas id="gameCanvas" width="680" height="680"></canvas>

    <div class="overlay" id="gameOverOverlay">
      <div class="game-over-title">FIM DE JOGO</div>
      <div id="deathReason" style="color: #e2e8f0; font-size: 0.95rem;">A cobrinha colidiu com o próprio corpo.</div>
      <div class="final-score-box">
        <div class="final-score-label">Placar Final</div>
        <div class="final-score-value" id="finalScoreDisplay">0</div>
      </div>
      <button class="restart-btn" id="restartBtn" type="button">Reiniciar Jogo</button>
    </div>
  </div>

<script>
(() => {
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreDisplay = document.getElementById("scoreDisplay");
  const fruitNameDisplay = document.getElementById("fruitNameDisplay");
  const speedDisplay = document.getElementById("speedDisplay");
  const overlay = document.getElementById("gameOverOverlay");
  const deathReason = document.getElementById("deathReason");
  const finalScoreDisplay = document.getElementById("finalScoreDisplay");
  const restartBtn = document.getElementById("restartBtn");
  const colorButtons = Array.from(document.querySelectorAll(".color-btn"));

  // Paletas disponíveis para a cobrinha principal
  const SNAKE_THEMES = {
    green: {
      light: "#4ade80",
      mid: "#22c55e",
      dark: "#15803d",
      deep: "#14532d",
      outline: "#052e16",
      scaleA: "rgba(187, 247, 208, 0.30)",
      scaleB: "rgba(134, 239, 172, 0.22)"
    },
    blue: {
      light: "#60a5fa",
      mid: "#3b82f6",
      dark: "#1d4ed8",
      deep: "#1e3a8a",
      outline: "#0f172a",
      scaleA: "rgba(191, 219, 254, 0.32)",
      scaleB: "rgba(147, 197, 253, 0.22)"
    },
    purple: {
      light: "#c084fc",
      mid: "#a855f7",
      dark: "#7e22ce",
      deep: "#4c1d95",
      outline: "#1e1b4b",
      scaleA: "rgba(233, 213, 255, 0.32)",
      scaleB: "rgba(216, 180, 254, 0.22)"
    },
    orange: {
      light: "#fb923c",
      mid: "#f97316",
      dark: "#c2410c",
      deep: "#7c2d12",
      outline: "#270e06",
      scaleA: "rgba(254, 215, 170, 0.32)",
      scaleB: "rgba(253, 186, 116, 0.22)"
    },
    pink: {
      light: "#f472b6",
      mid: "#ec4899",
      dark: "#be185d",
      deep: "#831843",
      outline: "#2b0716",
      scaleA: "rgba(251, 207, 232, 0.32)",
      scaleB: "rgba(249, 168, 212, 0.22)"
    },
    gold: {
      light: "#fde047",
      mid: "#eab308",
      dark: "#a16207",
      deep: "#713f12",
      outline: "#291904",
      scaleA: "rgba(254, 249, 195, 0.35)",
      scaleB: "rgba(254, 240, 138, 0.24)"
    }
  };

  // Paletas das cobrinhas rivais na arena
  const RIVAL_PALETTES = [
    { light: "#fb7185", mid: "#e11d48", dark: "#9f1239", deep: "#4c0519", outline: "#2a040e" },
    { light: "#38bdf8", mid: "#0284c7", dark: "#0369a1", deep: "#0c4a6e", outline: "#082f49" },
    { light: "#facc15", mid: "#ca8a04", dark: "#854d0e", deep: "#422006", outline: "#1c1917" },
    { light: "#c084fc", mid: "#9333ea", dark: "#6b21a8", deep: "#3b0764", outline: "#1e1b4b" }
  ];

  let currentThemeKey = "green";

  colorButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const key = btn.getAttribute("data-color");
      if (SNAKE_THEMES[key]) {
        currentThemeKey = key;
        colorButtons.forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
      }
    });
  });

  // Arena maior, sem obstáculos internos
  const GRID_SIZE = 35;
  const CELL_SIZE = canvas.width / GRID_SIZE;
  const FOOD_COUNT = 9;
  const RIVAL_COUNT = 4;

  // Velocidade inicial baixa e aceleração progressiva ao comer frutas
  const INITIAL_STEP_MS = 195;
  const MIN_STEP_MS = 50;
  const SPEED_STEP_REDUCTION = 7.5;

  // Catálogo de comidas/frutas espalhadas pelo mapa
  const FOODS = [
    { name: "Maçã", emoji: "🍎", glow: "rgba(248, 113, 113, 0.36)" },
    { name: "Banana", emoji: "🍌", glow: "rgba(250, 204, 21, 0.36)" },
    { name: "Morango", emoji: "🍓", glow: "rgba(251, 113, 133, 0.36)" },
    { name: "Uva", emoji: "🍇", glow: "rgba(192, 132, 252, 0.36)" },
    { name: "Laranja", emoji: "🍊", glow: "rgba(251, 146, 60, 0.36)" },
    { name: "Melancia", emoji: "🍉", glow: "rgba(74, 222, 128, 0.36)" },
    { name: "Abacaxi", emoji: "🍍", glow: "rgba(250, 204, 21, 0.36)" },
    { name: "Hambúrguer", emoji: "🍔", glow: "rgba(251, 191, 36, 0.36)" },
    { name: "Pizza", emoji: "🍕", glow: "rgba(249, 115, 22, 0.36)" },
    { name: "Rosquinha", emoji: "🍩", glow: "rgba(244, 114, 182, 0.36)" }
  ];

  let snake = [];
  let prevSnake = [];
  let dir = { x: 1, y: 0 };
  let queuedDir = null;
  let pointerTarget = null;
  let foods = [];
  let rivals = [];
  let score = 0;
  let stepMs = INITIAL_STEP_MS;
  let lastStepTime = 0;
  let gameOver = false;

  function cloneSnake(arr) {
    return arr.map(seg => ({ x: seg.x, y: seg.y }));
  }

  function pickFoodIndex(avoidSet) {
    const candidates = FOODS.map((_, i) => i).filter(i => !avoidSet.has(i));
    const pool = candidates.length > 0 ? candidates : FOODS.map((_, i) => i);
    return pool[Math.floor(Math.random() * pool.length)];
  }

  function spawnSingleFood(excludeFoods = foods) {
    const occupied = new Set(snake.map(seg => `${seg.x},${seg.y}`));
    for (const r of rivals) {
      for (const seg of r.segments) {
        occupied.add(`${seg.x},${seg.y}`);
      }
    }
    for (const f of excludeFoods) {
      occupied.add(`${f.x},${f.y}`);
    }

    const freeCells = [];
    for (let x = 0; x < GRID_SIZE; x++) {
      for (let y = 0; y < GRID_SIZE; y++) {
        const key = `${x},${y}`;
        if (!occupied.has(key)) {
          freeCells.push({ x, y });
        }
      }
    }
    if (freeCells.length === 0) return null;

    const activeIndices = new Set(excludeFoods.map(f => f.index));
    const spot = freeCells[Math.floor(Math.random() * freeCells.length)];
    return {
      x: spot.x,
      y: spot.y,
      index: pickFoodIndex(activeIndices)
    };
  }

  function populateFoods() {
    foods = [];
    for (let i = 0; i < FOOD_COUNT; i++) {
      const nextFood = spawnSingleFood(foods);
      if (nextFood) foods.push(nextFood);
    }
  }

  function spawnRival(paletteIndex, avoidCellsSet) {
    const dirs = [
      { x: 1, y: 0 },
      { x: -1, y: 0 },
      { x: 0, y: 1 },
      { x: 0, y: -1 }
    ];

    for (let attempt = 0; attempt < 80; attempt++) {
      const d = dirs[Math.floor(Math.random() * dirs.length)];
      const hx = 4 + Math.floor(Math.random() * (GRID_SIZE - 8));
      const hy = 4 + Math.floor(Math.random() * (GRID_SIZE - 8));
      const segs = [
        { x: hx, y: hy },
        { x: hx - d.x, y: hy - d.y },
        { x: hx - d.x * 2, y: hy - d.y * 2 }
      ];

      const valid = segs.every(s =>
        s.x >= 1 && s.x < GRID_SIZE - 1 &&
        s.y >= 1 && s.y < GRID_SIZE - 1 &&
        !avoidCellsSet.has(`${s.x},${s.y}`)
      );

      if (valid) {
        segs.forEach(s => avoidCellsSet.add(`${s.x},${s.y}`));
        return {
          segments: segs,
          prevSegments: cloneSnake(segs),
          dir: d,
          palette: RIVAL_PALETTES[paletteIndex % RIVAL_PALETTES.length],
          eaten: 0
        };
      }
    }

    const fallback = [
      { x: 3, y: 3 },
      { x: 2, y: 3 },
      { x: 1, y: 3 }
    ];
    return {
      segments: fallback,
      prevSegments: cloneSnake(fallback),
      dir: { x: 1, y: 0 },
      palette: RIVAL_PALETTES[paletteIndex % RIVAL_PALETTES.length],
      eaten: 0
    };
  }

  function populateRivals() {
    const avoid = new Set(snake.map(seg => `${seg.x},${seg.y}`));
    rivals = [];
    for (let i = 0; i < RIVAL_COUNT; i++) {
      rivals.push(spawnRival(i, avoid));
    }
  }

  function updateHud() {
    scoreDisplay.textContent = String(score);
    const preview = foods.slice(0, 3).map(f => FOODS[f.index].emoji).join("");
    fruitNameDisplay.textContent = preview || "🍎";
    const multiplier = (INITIAL_STEP_MS / stepMs).toFixed(1);
    speedDisplay.textContent = `${multiplier}x`;
  }

  function triggerGameOver(reasonText) {
    gameOver = true;
    deathReason.textContent = reasonText;
    finalScoreDisplay.textContent = String(score);
    overlay.classList.add("visible");
  }

  function resetGame() {
    const mid = Math.floor(GRID_SIZE / 2);
    snake = [
      { x: mid, y: mid },
      { x: mid - 1, y: mid },
      { x: mid - 2, y: mid }
    ];
    prevSnake = cloneSnake(snake);
    dir = { x: 1, y: 0 };
    queuedDir = null;
    pointerTarget = null;
    score = 0;
    stepMs = INITIAL_STEP_MS;
    gameOver = false;
    lastStepTime = performance.now();
    overlay.classList.remove("visible");
    populateRivals();
    populateFoods();
    updateHud();
  }

  function updatePointerFromClientPos(clientX, clientY) {
    const rect = canvas.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;
    const normX = ((clientX - rect.left) / rect.width) * canvas.width;
    const normY = ((clientY - rect.top) / rect.height) * canvas.height;
    pointerTarget = {
      x: normX / CELL_SIZE,
      y: normY / CELL_SIZE
    };
    queuedDir = null;
  }

  canvas.addEventListener("mousemove", (e) => {
    updatePointerFromClientPos(e.clientX, e.clientY);
  });

  canvas.addEventListener("mousedown", (e) => {
    updatePointerFromClientPos(e.clientX, e.clientY);
  });

  canvas.addEventListener("touchstart", (e) => {
    if (e.touches.length > 0) {
      e.preventDefault();
      updatePointerFromClientPos(e.touches[0].clientX, e.touches[0].clientY);
    }
  }, { passive: false });

  canvas.addEventListener("touchmove", (e) => {
    if (e.touches.length > 0) {
      e.preventDefault();
      updatePointerFromClientPos(e.touches[0].clientX, e.touches[0].clientY);
    }
  }, { passive: false });

  function handleArrowKey(e) {
    let nextCandidate = null;
    if (e.key === "ArrowUp") nextCandidate = { x: 0, y: -1 };
    else if (e.key === "ArrowDown") nextCandidate = { x: 0, y: 1 };
    else if (e.key === "ArrowLeft") nextCandidate = { x: -1, y: 0 };
    else if (e.key === "ArrowRight") nextCandidate = { x: 1, y: 0 };
    else return;

    e.preventDefault();
    pointerTarget = null;

    const refDir = queuedDir || dir;
    const isOpposite = (nextCandidate.x === -refDir.x && nextCandidate.y === -refDir.y);
    if (!isOpposite) {
      queuedDir = nextCandidate;
    }
  }

  window.addEventListener("keydown", handleArrowKey, { passive: false });
  try {
    if (window.parent && window.parent !== window) {
      window.parent.addEventListener("keydown", handleArrowKey, { passive: false });
    }
  } catch (_) {}

  restartBtn.addEventListener("click", () => {
    resetGame();
  });

  function chooseDirection() {
    if (queuedDir) {
      const isOpposite = (queuedDir.x === -dir.x && queuedDir.y === -dir.y);
      if (!isOpposite) {
        dir = queuedDir;
      }
      queuedDir = null;
      return;
    }

    if (!pointerTarget || snake.length === 0) return;
    const head = snake[0];
    const dx = pointerTarget.x - (head.x + 0.5);
    const dy = pointerTarget.y - (head.y + 0.5);

    if (Math.hypot(dx, dy) < 0.35) return;

    const candidates = [];
    if (Math.abs(dx) >= Math.abs(dy)) {
      candidates.push({ x: dx > 0 ? 1 : -1, y: 0 });
      candidates.push({ x: 0, y: dy > 0 ? 1 : -1 });
    } else {
      candidates.push({ x: 0, y: dy > 0 ? 1 : -1 });
      candidates.push({ x: dx > 0 ? 1 : -1, y: 0 });
    }

    for (const cand of candidates) {
      const isOpposite = (cand.x === -dir.x && cand.y === -dir.y);
      if (!isOpposite) {
        dir = cand;
        break;
      }
    }
  }

  function stepRivals() {
    const allDirs = [
      { x: 1, y: 0 },
      { x: -1, y: 0 },
      { x: 0, y: 1 },
      { x: 0, y: -1 }
    ];

    for (let rIdx = 0; rIdx < rivals.length; rIdx++) {
      const r = rivals[rIdx];
      r.prevSegments = cloneSnake(r.segments);
      const rHead = r.segments[0];

      const validDirs = allDirs.filter(d => {
        if (d.x === -r.dir.x && d.y === -r.dir.y) return false;
        const nx = rHead.x + d.x;
        const ny = rHead.y + d.y;
        if (nx < 0 || nx >= GRID_SIZE || ny < 0 || ny >= GRID_SIZE) return false;
        const hitsOwn = r.segments.slice(0, -1).some(s => s.x === nx && s.y === ny);
        return !hitsOwn;
      });

      if (validDirs.length === 0) {
        const avoid = new Set([
          ...snake.map(s => `${s.x},${s.y}`),
          ...rivals.flatMap((other, idx) => idx === rIdx ? [] : other.segments.map(s => `${s.x},${s.y}`))
        ]);
        rivals[rIdx] = spawnRival(rIdx, avoid);
        continue;
      }

      // Escolhe direção tendendo à comida mais próxima quando possível
      let chosen = validDirs[Math.floor(Math.random() * validDirs.length)];
      if (foods.length > 0 && Math.random() < 0.72) {
        let bestDist = Infinity;
        for (const d of validDirs) {
          const nx = rHead.x + d.x;
          const ny = rHead.y + d.y;
          for (const f of foods) {
            const dist = Math.abs(f.x - nx) + Math.abs(f.y - ny);
            if (dist < bestDist) {
              bestDist = dist;
              chosen = d;
            }
          }
        }
      }

      r.dir = chosen;
      const nextX = rHead.x + r.dir.x;
      const nextY = rHead.y + r.dir.y;
      const nextHead = { x: nextX, y: nextY };

      const rivalFoodIdx = foods.findIndex(f => f.x === nextX && f.y === nextY);
      const willEat = rivalFoodIdx !== -1;

      r.segments.unshift(nextHead);
      if (willEat) {
        r.eaten += 1;
        const remaining = foods.filter((_, idx) => idx !== rivalFoodIdx);
        const replacement = spawnSingleFood(remaining);
        foods = replacement ? [...remaining, replacement] : remaining;
        updateHud();
      } else {
        r.segments.pop();
      }
    }
  }

  function step() {
    if (gameOver) return;

    prevSnake = cloneSnake(snake);
    chooseDirection();

    const head = snake[0];
    const nextX = head.x + dir.x;
    const nextY = head.y + dir.y;

    if (nextX < 0 || nextX >= GRID_SIZE || nextY < 0 || nextY >= GRID_SIZE) {
      triggerGameOver("A cobrinha bateu na borda da arena.");
      return;
    }

    const nextHead = { x: nextX, y: nextY };
    const eatenIndex = foods.findIndex(f => f.x === nextX && f.y === nextY);
    const willEat = eatenIndex !== -1;

    const bodyToCheck = willEat ? snake : snake.slice(0, snake.length - 1);
    const hitSelf = bodyToCheck.some(seg => seg.x === nextHead.x && seg.y === nextHead.y);

    if (hitSelf) {
      triggerGameOver("A cobrinha colidiu com o próprio corpo.");
      return;
    }

    // Colisão com outras cobrinhas antes de avançar
    const hitRivalBeforeMove = rivals.some(r =>
      r.segments.some(seg => seg.x === nextHead.x && seg.y === nextHead.y)
    );
    if (hitRivalBeforeMove) {
      triggerGameOver("A cobrinha colidiu com outra cobrinha.");
      return;
    }

    snake.unshift(nextHead);

    if (willEat) {
      score += 1;
      stepMs = Math.max(MIN_STEP_MS, stepMs - SPEED_STEP_REDUCTION);
      const remaining = foods.filter((_, idx) => idx !== eatenIndex);
      const replacement = spawnSingleFood(remaining);
      foods = replacement ? [...remaining, replacement] : remaining;
      updateHud();
    } else {
      snake.pop();
    }

    stepRivals();

    // Verifica colisão após as outras cobrinhas se moverem
    const currentHead = snake[0];
    const hitRivalAfterMove = rivals.some(r =>
      r.segments.some(seg => seg.x === currentHead.x && seg.y === currentHead.y)
    );
    if (hitRivalAfterMove) {
      triggerGameOver("A cobrinha colidiu com outra cobrinha.");
    }
  }

  function drawBackground() {
    const bgGrad = ctx.createLinearGradient(0, 0, canvas.width, canvas.height);
    bgGrad.addColorStop(0, "#166534");
    bgGrad.addColorStop(0.5, "#14532d");
    bgGrad.addColorStop(1, "#0f3f22");
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    const stripeSize = CELL_SIZE * 3;
    for (let gx = 0; gx < Math.ceil(GRID_SIZE / 3); gx++) {
      for (let gy = 0; gy < Math.ceil(GRID_SIZE / 3); gy++) {
        if ((gx + gy) % 2 === 0) {
          ctx.fillStyle = "rgba(134, 239, 172, 0.055)";
          ctx.fillRect(gx * stripeSize, gy * stripeSize, stripeSize, stripeSize);
        }
      }
    }

    ctx.save();
    ctx.strokeStyle = "rgba(248, 113, 113, 0.45)";
    ctx.lineWidth = 4;
    ctx.strokeRect(2, 2, canvas.width - 4, canvas.height - 4);
    ctx.restore();
  }

  function drawFoods(now) {
    foods.forEach((f, i) => {
      const foodItem = FOODS[f.index];
      const fx = f.x * CELL_SIZE + CELL_SIZE / 2;
      const fy = f.y * CELL_SIZE + CELL_SIZE / 2;
      const pulse = 1 + Math.sin(now * 0.0065 + i * 1.1) * 0.085;

      ctx.save();
      const glowGrad = ctx.createRadialGradient(fx, fy, CELL_SIZE * 0.15, fx, fy, CELL_SIZE * 1.48 * pulse);
      glowGrad.addColorStop(0, foodItem.glow);
      glowGrad.addColorStop(1, "rgba(0, 0, 0, 0)");
      ctx.fillStyle = glowGrad;
      ctx.beginPath();
      ctx.arc(fx, fy, CELL_SIZE * 1.48 * pulse, 0, Math.PI * 2);
      ctx.fill();

      const fontSize = Math.floor(CELL_SIZE * 1.44 * pulse);
      ctx.font = `${fontSize}px "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", sans-serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.shadowColor = "rgba(0, 0, 0, 0.45)";
      ctx.shadowBlur = 9;
      ctx.shadowOffsetY = 3;
      ctx.fillText(foodItem.emoji, fx, fy + 1);
      ctx.restore();
    });
  }

  function getFreeSmoothPositions(segmentsArr, prevSegmentsArr, interpT) {
    return segmentsArr.map((seg, i) => {
      const prev = prevSegmentsArr[Math.min(i, prevSegmentsArr.length - 1)] || seg;
      const ix = prev.x + (seg.x - prev.x) * interpT;
      const iy = prev.y + (seg.y - prev.y) * interpT;

      return {
        x: ix * CELL_SIZE + CELL_SIZE / 2,
        y: iy * CELL_SIZE + CELL_SIZE / 2
      };
    });
  }

  function getFatnessMultiplier(pointsCount) {
    return 1 + Math.min(0.85, pointsCount * 0.045);
  }

  function segmentRadius(index, total, pointsCount) {
    const fat = getFatnessMultiplier(pointsCount);
    if (index === 0) return CELL_SIZE * 0.52 * fat;
    const t = index / Math.max(1, total - 1);
    const neckFactor = index === 1 ? 0.9 : 1.0;
    const taper = Math.pow(1 - t * 0.72, 0.85);
    return CELL_SIZE * 0.45 * neckFactor * taper * fat;
  }

  function drawSnakeEntity(segmentsArr, prevSegmentsArr, currentDir, palette, pointsCount, interpT, now, showTongue) {
    if (segmentsArr.length === 0) return;

    const centers = getFreeSmoothPositions(segmentsArr, prevSegmentsArr, interpT);
    const total = centers.length;

    ctx.save();
    ctx.lineCap = "round";
    ctx.lineJoin = "round";

    ctx.save();
    ctx.shadowColor = "rgba(0, 0, 0, 0.42)";
    ctx.shadowBlur = 10;
    ctx.shadowOffsetX = 2;
    ctx.shadowOffsetY = 5;
    for (let i = total - 1; i > 0; i--) {
      const a = centers[i];
      const b = centers[i - 1];
      const r = Math.max(segmentRadius(i, total, pointsCount), segmentRadius(i - 1, total, pointsCount));
      ctx.strokeStyle = "rgba(4, 20, 10, 0.45)";
      ctx.lineWidth = r * 2;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.lineTo(b.x, b.y);
      ctx.stroke();
    }
    ctx.restore();

    for (let i = total - 1; i > 0; i--) {
      const a = centers[i];
      const b = centers[i - 1];
      const r = Math.max(segmentRadius(i, total, pointsCount), segmentRadius(i - 1, total, pointsCount));
      ctx.strokeStyle = palette.outline;
      ctx.lineWidth = r * 2 + 3.2;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.lineTo(b.x, b.y);
      ctx.stroke();
    }

    for (let i = total - 1; i > 0; i--) {
      const a = centers[i];
      const b = centers[i - 1];
      const r = Math.max(segmentRadius(i, total, pointsCount), segmentRadius(i - 1, total, pointsCount));
      ctx.strokeStyle = i % 2 === 0 ? palette.mid : palette.dark;
      ctx.lineWidth = r * 2;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.lineTo(b.x, b.y);
      ctx.stroke();
    }

    for (let i = total - 1; i >= 1; i--) {
      const c = centers[i];
      const r = segmentRadius(i, total, pointsCount);
      const prevC = centers[i - 1];
      const angle = Math.atan2(prevC.y - c.y, prevC.x - c.x);

      ctx.fillStyle = i % 2 === 0 ? palette.mid : palette.dark;
      ctx.beginPath();
      ctx.arc(c.x, c.y, r, 0, Math.PI * 2);
      ctx.fill();

      if (r > 3.2) {
        ctx.save();
        ctx.translate(c.x, c.y);
        ctx.rotate(angle);
        ctx.fillStyle = palette.scaleA || "rgba(255, 255, 255, 0.24)";
        ctx.beginPath();
        ctx.ellipse(0, 0, r * 0.55, r * 0.34, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }
    }

    const head = centers[0];
    const headR = segmentRadius(0, total, pointsCount);
    const tongueCycle = Math.sin(now * 0.013);
    if (showTongue && !gameOver && tongueCycle > -0.1) {
      const ext = headR * (0.45 + Math.max(0, tongueCycle) * 0.45);
      const baseX = head.x + currentDir.x * (headR * 0.88);
      const baseY = head.y + currentDir.y * (headR * 0.88);
      const tipX = baseX + currentDir.x * ext;
      const tipY = baseY + currentDir.y * ext;
      const perpX = -currentDir.y;
      const perpY = currentDir.x;
      const forkLen = headR * 0.24;
      const forkSpread = headR * 0.16;

      ctx.strokeStyle = "#e11d48";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(baseX, baseY);
      ctx.lineTo(tipX, tipY);
      ctx.lineTo(tipX + currentDir.x * forkLen + perpX * forkSpread, tipY + currentDir.y * forkLen + perpY * forkSpread);
      ctx.moveTo(tipX, tipY);
      ctx.lineTo(tipX + currentDir.x * forkLen - perpX * forkSpread, tipY + currentDir.y * forkLen - perpY * forkSpread);
      ctx.stroke();
    }

    const headAngle = Math.atan2(currentDir.y, currentDir.x);
    ctx.save();
    ctx.translate(head.x, head.y);
    ctx.rotate(headAngle);

    const headGrad = ctx.createRadialGradient(-headR * 0.15, 0, headR * 0.1, 0, 0, headR * 1.2);
    headGrad.addColorStop(0, palette.light);
    headGrad.addColorStop(0.65, palette.mid);
    headGrad.addColorStop(1, palette.deep);

    ctx.fillStyle = headGrad;
    ctx.strokeStyle = palette.outline;
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.ellipse(0, 0, headR * 1.16, headR * 0.94, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = palette.outline;
    ctx.beginPath();
    ctx.arc(headR * 0.72, -headR * 0.22, 1.3, 0, Math.PI * 2);
    ctx.arc(headR * 0.72, headR * 0.22, 1.3, 0, Math.PI * 2);
    ctx.fill();

    const eyeX = headR * 0.22;
    const eyeY = headR * 0.56;
    const eyeR = Math.max(3.2, headR * 0.25);

    for (const side of [-1, 1]) {
      const ey = eyeY * side;
      ctx.fillStyle = "#fef08a";
      ctx.strokeStyle = palette.outline;
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.arc(eyeX, ey, eyeR, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.ellipse(eyeX + 0.6, ey, eyeR * 0.28, eyeR * 0.72, 0, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(eyeX + eyeR * 0.28, ey - eyeR * 0.28, eyeR * 0.2, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.restore();
    ctx.restore();
  }

  function drawAllSnakes(interpT, now) {
    for (const r of rivals) {
      drawSnakeEntity(r.segments, r.prevSegments, r.dir, r.palette, r.eaten, interpT, now, false);
    }
    const playerTheme = SNAKE_THEMES[currentThemeKey] || SNAKE_THEMES.green;
    drawSnakeEntity(snake, prevSnake, dir, playerTheme, score, interpT, now, true);
  }

  function drawPointerGuide() {
    if (!pointerTarget || gameOver) return;
    const tx = pointerTarget.x * CELL_SIZE;
    const ty = pointerTarget.y * CELL_SIZE;
    ctx.save();
    ctx.strokeStyle = "rgba(255, 255, 255, 0.35)";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(tx, ty, CELL_SIZE * 0.48, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();
  }

  function draw(now, interpT) {
    drawBackground();
    drawPointerGuide();
    drawFoods(now);
    drawAllSnakes(interpT, now);
  }

  function loop(now) {
    if (!lastStepTime) lastStepTime = now;
    const elapsed = now - lastStepTime;

    if (!gameOver && elapsed >= stepMs) {
      lastStepTime = now - (elapsed % stepMs);
      step();
    }

    const interpT = gameOver ? 1 : Math.min(1, Math.max(0, (now - lastStepTime) / stepMs));
    draw(now, interpT);
    requestAnimationFrame(loop);
  }

  resetGame();
  requestAnimationFrame(loop);
})();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=825, scrolling=False)
