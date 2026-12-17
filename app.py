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
            padding-top: 1.5rem;
            padding-bottom: 1.5rem;
            max-width: 680px;
        }
        h1 {
            text-align: center;
            margin-bottom: 0.25rem;
        }
        .subtitle {
            text-align: center;
            color: #64748b;
            font-size: 0.95rem;
            margin-bottom: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🐍 Jogo da Cobrinha")
st.markdown(
    '<div class="subtitle">Mova o mouse ou arraste/toque na tela para guiar a cobrinha</div>',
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
  .hud {
    width: 100%;
    max-width: 540px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: linear-gradient(135deg, #fff1f2 0%, #f0f9ff 50%, #fefce8 100%);
    border: 1px solid #cbd5e1;
    border-radius: 14px;
    padding: 10px 18px;
    margin-bottom: 10px;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08);
  }
  .hud-item {
    display: flex;
    flex-direction: column;
  }
  .hud-label {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #475569;
    font-weight: 700;
  }
  .hud-value {
    font-size: 1.35rem;
    font-weight: 800;
    color: #0f172a;
  }
  .canvas-wrapper {
    position: relative;
    width: 100%;
    max-width: 540px;
    aspect-ratio: 1 / 1;
    border-radius: 16px;
    overflow: hidden;
    border: 2px solid #334155;
    box-shadow: 0 16px 34px rgba(15, 23, 42, 0.32);
    background: #090d1e;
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
    background: rgba(9, 13, 30, 0.86);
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
    color: #f87171;
    margin: 0 0 8px 0;
    letter-spacing: 0.02em;
  }
  .final-score-box {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 12px;
    padding: 14px 28px;
    margin: 12px 0 20px 0;
  }
  .final-score-label {
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #cbd5e1;
  }
  .final-score-value {
    font-size: 2.4rem;
    font-weight: 900;
    color: #4ade80;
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
  <div class="hud">
    <div class="hud-item">
      <span class="hud-label">Placar</span>
      <span class="hud-value" id="scoreDisplay">0</span>
    </div>
    <div class="hud-item" style="text-align: center;">
      <span class="hud-label">Fruta Atual</span>
      <span class="hud-value" id="fruitNameDisplay">🍎</span>
    </div>
    <div class="hud-item" style="text-align: right;">
      <span class="hud-label">Velocidade</span>
      <span class="hud-value" id="speedDisplay">1.0x</span>
    </div>
  </div>

  <div class="canvas-wrapper">
    <canvas id="gameCanvas" width="540" height="540"></canvas>

    <div class="overlay" id="gameOverOverlay">
      <div class="game-over-title">FIM DE JOGO</div>
      <div style="color: #cbd5e1; font-size: 0.95rem;">A cobrinha colidiu com o próprio corpo.</div>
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
  const finalScoreDisplay = document.getElementById("finalScoreDisplay");
  const restartBtn = document.getElementById("restartBtn");

  // Grade aberta, sem obstáculos
  const GRID_SIZE = 27;
  const CELL_SIZE = canvas.width / GRID_SIZE;

  // Velocidade inicial baixa (ms por passo) e aceleração progressiva
  const INITIAL_STEP_MS = 190;
  const MIN_STEP_MS = 65;
  const SPEED_STEP_REDUCTION = 4.5;

  // Catálogo de frutas para troca a cada ponto
  const FRUITS = [
    { name: "Maçã", emoji: "🍎", glow: "rgba(248, 113, 113, 0.45)" },
    { name: "Banana", emoji: "🍌", glow: "rgba(250, 204, 21, 0.45)" },
    { name: "Morango", emoji: "🍓", glow: "rgba(251, 113, 133, 0.45)" },
    { name: "Uva", emoji: "🍇", glow: "rgba(192, 132, 252, 0.45)" },
    { name: "Laranja", emoji: "🍊", glow: "rgba(251, 146, 60, 0.45)" },
    { name: "Melancia", emoji: "🍉", glow: "rgba(74, 222, 128, 0.45)" },
    { name: "Abacaxi", emoji: "🍍", glow: "rgba(250, 204, 21, 0.45)" }
  ];

  let snake = [];
  let prevSnake = [];
  let dir = { x: 1, y: 0 };
  let pointerTarget = null;
  let fruit = { x: 18, y: 13, index: 0 };
  let score = 0;
  let stepMs = INITIAL_STEP_MS;
  let lastStepTime = 0;
  let gameOver = false;
  let lastFruitIndex = -1;

  function cloneSnake(arr) {
    return arr.map(seg => ({ x: seg.x, y: seg.y }));
  }

  function pickNextFruitIndex() {
    if (FRUITS.length === 1) return 0;
    let idx = Math.floor(Math.random() * FRUITS.length);
    if (idx === lastFruitIndex) {
      idx = (idx + 1) % FRUITS.length;
    }
    lastFruitIndex = idx;
    return idx;
  }

  function spawnFruit() {
    const occupied = new Set(snake.map(seg => `${seg.x},${seg.y}`));
    const freeCells = [];
    for (let x = 0; x < GRID_SIZE; x++) {
      for (let y = 0; y < GRID_SIZE; y++) {
        const key = `${x},${y}`;
        if (!occupied.has(key)) {
          freeCells.push({ x, y });
        }
      }
    }
    if (freeCells.length === 0) return;
    const spot = freeCells[Math.floor(Math.random() * freeCells.length)];
    fruit = {
      x: spot.x,
      y: spot.y,
      index: pickNextFruitIndex()
    };
  }

  function updateHud() {
    scoreDisplay.textContent = String(score);
    const currentFruit = FRUITS[fruit.index];
    fruitNameDisplay.textContent = currentFruit.emoji;
    const multiplier = (INITIAL_STEP_MS / stepMs).toFixed(1);
    speedDisplay.textContent = `${multiplier}x`;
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
    pointerTarget = null;
    score = 0;
    stepMs = INITIAL_STEP_MS;
    gameOver = false;
    lastStepTime = performance.now();
    overlay.classList.remove("visible");
    spawnFruit();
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

  restartBtn.addEventListener("click", () => {
    resetGame();
  });

  function chooseDirectionFromPointer() {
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

  function step() {
    if (gameOver) return;

    prevSnake = cloneSnake(snake);
    chooseDirectionFromPointer();

    const head = snake[0];
    const nextX = (head.x + dir.x + GRID_SIZE) % GRID_SIZE;
    const nextY = (head.y + dir.y + GRID_SIZE) % GRID_SIZE;
    const nextHead = { x: nextX, y: nextY };

    const willEat = (nextX === fruit.x && nextY === fruit.y);
    const bodyToCheck = willEat ? snake : snake.slice(0, snake.length - 1);
    const hitSelf = bodyToCheck.some(seg => seg.x === nextHead.x && seg.y === nextHead.y);

    if (hitSelf) {
      gameOver = true;
      finalScoreDisplay.textContent = String(score);
      overlay.classList.add("visible");
      return;
    }

    snake.unshift(nextHead);

    if (willEat) {
      score += 1;
      stepMs = Math.max(MIN_STEP_MS, stepMs - SPEED_STEP_REDUCTION);
      spawnFruit();
      updateHud();
    } else {
      snake.pop();
    }
  }

  function drawBackground(now) {
    // Fundo mais colorido com gradiente vibrante em tons de violeta, azul e índigo
    const bgGrad = ctx.createLinearGradient(0, 0, canvas.width, canvas.height);
    bgGrad.addColorStop(0, "#1e1b4b");
    bgGrad.addColorStop(0.5, "#0f2942");
    bgGrad.addColorStop(1, "#132a2e");
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Manchas de luz coloridas suaves em movimento lento
    const orbs = [
      {
        x: canvas.width * (0.25 + Math.cos(now * 0.0004) * 0.14),
        y: canvas.height * (0.28 + Math.sin(now * 0.00035) * 0.12),
        r: canvas.width * 0.42,
        color: "rgba(168, 85, 247, 0.18)"
      },
      {
        x: canvas.width * (0.76 + Math.sin(now * 0.00032) * 0.14),
        y: canvas.height * (0.32 + Math.cos(now * 0.00038) * 0.12),
        r: canvas.width * 0.4,
        color: "rgba(56, 189, 248, 0.18)"
      },
      {
        x: canvas.width * (0.5 + Math.cos(now * 0.00028) * 0.16),
        y: canvas.height * (0.76 + Math.sin(now * 0.00034) * 0.12),
        r: canvas.width * 0.44,
        color: "rgba(251, 146, 60, 0.14)"
      },
      {
        x: canvas.width * (0.72 + Math.cos(now * 0.0003) * 0.1),
        y: canvas.height * (0.72 + Math.sin(now * 0.0003) * 0.1),
        r: canvas.width * 0.36,
        color: "rgba(52, 211, 153, 0.15)"
      }
    ];

    for (const orb of orbs) {
      const grad = ctx.createRadialGradient(orb.x, orb.y, 10, orb.x, orb.y, orb.r);
      grad.addColorStop(0, orb.color);
      grad.addColorStop(1, "rgba(0, 0, 0, 0)");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(orb.x, orb.y, orb.r, 0, Math.PI * 2);
      ctx.fill();
    }

    // Pontos coloridos discretos na grade
    const dotColors = [
      "rgba(244, 114, 182, 0.18)",
      "rgba(56, 189, 248, 0.18)",
      "rgba(250, 204, 21, 0.18)",
      "rgba(74, 222, 128, 0.18)"
    ];
    for (let x = 1; x < GRID_SIZE; x++) {
      for (let y = 1; y < GRID_SIZE; y++) {
        const c = dotColors[(x + y) % dotColors.length];
        ctx.fillStyle = c;
        ctx.beginPath();
        ctx.arc(x * CELL_SIZE, y * CELL_SIZE, 1.5, 0, Math.PI * 2);
        ctx.fill();
      }
    }
  }

  function drawFruit(now) {
    const currentFruit = FRUITS[fruit.index];
    const fx = fruit.x * CELL_SIZE + CELL_SIZE / 2;
    const fy = fruit.y * CELL_SIZE + CELL_SIZE / 2;
    const pulse = 1 + Math.sin(now * 0.0065) * 0.085;

    ctx.save();
    const glowGrad = ctx.createRadialGradient(fx, fy, CELL_SIZE * 0.15, fx, fy, CELL_SIZE * 1.48 * pulse);
    glowGrad.addColorStop(0, currentFruit.glow);
    glowGrad.addColorStop(1, "rgba(0, 0, 0, 0)");
    ctx.fillStyle = glowGrad;
    ctx.beginPath();
    ctx.arc(fx, fy, CELL_SIZE * 1.48 * pulse, 0, Math.PI * 2);
    ctx.fill();

    const fontSize = Math.floor(CELL_SIZE * 1.44 * pulse);
    ctx.font = `${fontSize}px "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", sans-serif`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.shadowColor = "rgba(0, 0, 0, 0.5)";
    ctx.shadowBlur = 10;
    ctx.shadowOffsetY = 3;
    ctx.fillText(currentFruit.emoji, fx, fy + 1);
    ctx.restore();
  }

  function easeInOutSine(t) {
    return -(Math.cos(Math.PI * t) - 1) / 2;
  }

  function getSmoothPositions(interpT, now) {
    const eased = easeInOutSine(interpT);
    const total = snake.length;

    return snake.map((seg, i) => {
      const prev = prevSnake[Math.min(i, prevSnake.length - 1)] || seg;
      const dx = seg.x - prev.x;
      const dy = seg.y - prev.y;

      const wrapped = Math.abs(dx) > 1 || Math.abs(dy) > 1;
      const ix = wrapped ? seg.x : prev.x + dx * eased;
      const iy = wrapped ? seg.y : prev.y + dy * eased;

      let waveX = 0;
      let waveY = 0;
      if (i > 0 && !wrapped) {
        const segDx = wrapped ? dir.x : (seg.x - prev.x || dir.x);
        const segDy = wrapped ? dir.y : (seg.y - prev.y || dir.y);
        const len = Math.hypot(segDx, segDy) || 1;
        const perpX = -segDy / len;
        const perpY = segDx / len;
        const waveAmp = Math.min(0.1, (i / Math.max(1, total)) * 0.1);
        const phase = now * 0.007 - i * 0.65;
        const offset = Math.sin(phase) * waveAmp;
        waveX = perpX * offset;
        waveY = perpY * offset;
      }

      return {
        x: (ix + waveX) * CELL_SIZE + CELL_SIZE / 2,
        y: (iy + waveY) * CELL_SIZE + CELL_SIZE / 2
      };
    });
  }

  function circularSegmentRadius(index, total) {
    if (index === 0) return CELL_SIZE * 0.5;
    const t = index / Math.max(1, total - 1);
    // Círculos bem definidos que vão reduzindo suavemente até a cauda
    return CELL_SIZE * (0.43 * (1 - t * 0.62));
  }

  function drawSnake(interpT, now) {
    if (snake.length === 0) return;

    const centers = getSmoothPositions(interpT, now);
    const total = centers.length;

    ctx.save();

    // Desenha da cauda até a cabeça para cada círculo aparecer nítido e sobreposto com naturalidade
    for (let i = total - 1; i >= 1; i--) {
      const c = centers[i];
      const r = circularSegmentRadius(i, total);
      const t = i / Math.max(1, total - 1);

      ctx.fillStyle = t < 0.5 ? "#22c55e" : "#16a34a";
      ctx.strokeStyle = "#064e3b";
      ctx.lineWidth = 2;

      ctx.beginPath();
      ctx.arc(c.x, c.y, r, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      // Pequeno brilho circular interno para reforçar o formato de esfera/círculo
      if (r > 4) {
        ctx.fillStyle = "rgba(255, 255, 255, 0.18)";
        ctx.beginPath();
        ctx.arc(c.x - r * 0.25, c.y - r * 0.25, r * 0.32, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // Cabeça circular em destaque
    const head = centers[0];
    const headR = circularSegmentRadius(0, total);

    ctx.shadowColor = "rgba(74, 222, 128, 0.38)";
    ctx.shadowBlur = 12;
    ctx.fillStyle = "#4ade80";
    ctx.strokeStyle = "#064e3b";
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.arc(head.x, head.y, headR, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.shadowBlur = 0;

    // Olhos circulares com brilho
    const perpX = -dir.y;
    const perpY = dir.x;
    const eyeFwd = headR * 0.26;
    const eyeSide = headR * 0.45;
    const eyeR = Math.max(3, headR * 0.24);

    const e1x = head.x + dir.x * eyeFwd + perpX * eyeSide;
    const e1y = head.y + dir.y * eyeFwd + perpY * eyeSide;
    const e2x = head.x + dir.x * eyeFwd - perpX * eyeSide;
    const e2y = head.y + dir.y * eyeFwd - perpY * eyeSide;

    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(e1x, e1y, eyeR, 0, Math.PI * 2);
    ctx.arc(e2x, e2y, eyeR, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#052e16";
    ctx.beginPath();
    ctx.arc(e1x + dir.x * 1.1, e1y + dir.y * 1.1, eyeR * 0.58, 0, Math.PI * 2);
    ctx.arc(e2x + dir.x * 1.1, e2y + dir.y * 1.1, eyeR * 0.58, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(e1x + dir.x * 1.4 - perpX * 0.5, e1y + dir.y * 1.4 - perpY * 0.5, eyeR * 0.22, 0, Math.PI * 2);
    ctx.arc(e2x + dir.x * 1.4 + perpX * 0.5, e2y + dir.y * 1.4 + perpY * 0.5, eyeR * 0.22, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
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
    drawBackground(now);
    drawPointerGuide();
    drawFruit(now);
    drawSnake(interpT, now);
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

components.html(GAME_HTML, height=640, scrolling=False)
