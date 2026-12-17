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
    background: linear-gradient(135deg, #f8fafc 0%, #e0f2fe 100%);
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
    border: 2px solid #1e293b;
    box-shadow: 0 16px 34px rgba(15, 23, 42, 0.28);
    background: #050d18;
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
    background: rgba(5, 13, 24, 0.86);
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
    { name: "Maçã", emoji: "🍎", glow: "rgba(248, 113, 113, 0.42)" },
    { name: "Banana", emoji: "🍌", glow: "rgba(250, 204, 21, 0.42)" },
    { name: "Morango", emoji: "🍓", glow: "rgba(251, 113, 133, 0.42)" },
    { name: "Uva", emoji: "🍇", glow: "rgba(192, 132, 252, 0.42)" },
    { name: "Laranja", emoji: "🍊", glow: "rgba(251, 146, 60, 0.42)" },
    { name: "Melancia", emoji: "🍉", glow: "rgba(74, 222, 128, 0.42)" },
    { name: "Abacaxi", emoji: "🍍", glow: "rgba(250, 204, 21, 0.42)" }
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
    // Fundo em camadas com gradiente radial profundo e luzes suaves
    const bgGrad = ctx.createRadialGradient(
      canvas.width * 0.5,
      canvas.height * 0.45,
      canvas.width * 0.04,
      canvas.width * 0.5,
      canvas.height * 0.5,
      canvas.width * 0.75
    );
    bgGrad.addColorStop(0, "#15324b");
    bgGrad.addColorStop(0.55, "#0b1c2e");
    bgGrad.addColorStop(1, "#050d18");
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Nebulosa/luz ambiente sutil que oscila devagar
    const driftX = canvas.width * (0.5 + Math.cos(now * 0.0004) * 0.18);
    const driftY = canvas.height * (0.5 + Math.sin(now * 0.00035) * 0.18);
    const ambientGrad = ctx.createRadialGradient(driftX, driftY, 10, driftX, driftY, canvas.width * 0.45);
    ambientGrad.addColorStop(0, "rgba(34, 197, 94, 0.07)");
    ambientGrad.addColorStop(0.6, "rgba(56, 189, 248, 0.04)");
    ambientGrad.addColorStop(1, "rgba(0, 0, 0, 0)");
    ctx.fillStyle = ambientGrad;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Padrão alternado de pontos para dar profundidade sem poluir
    for (let x = 1; x < GRID_SIZE; x++) {
      for (let y = 1; y < GRID_SIZE; y++) {
        const isMajor = (x % 3 === 0 && y % 3 === 0);
        ctx.fillStyle = isMajor ? "rgba(186, 230, 253, 0.16)" : "rgba(125, 211, 252, 0.06)";
        ctx.beginPath();
        ctx.arc(x * CELL_SIZE, y * CELL_SIZE, isMajor ? 2.1 : 1.3, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // Vinheta suave nas bordas
    const vignette = ctx.createRadialGradient(
      canvas.width * 0.5,
      canvas.height * 0.5,
      canvas.width * 0.35,
      canvas.width * 0.5,
      canvas.height * 0.5,
      canvas.width * 0.72
    );
    vignette.addColorStop(0, "rgba(0, 0, 0, 0)");
    vignette.addColorStop(1, "rgba(2, 6, 14, 0.48)");
    ctx.fillStyle = vignette;
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  }

  function drawFruit(now) {
    const currentFruit = FRUITS[fruit.index];
    const fx = fruit.x * CELL_SIZE + CELL_SIZE / 2;
    const fy = fruit.y * CELL_SIZE + CELL_SIZE / 2;
    const pulse = 1 + Math.sin(now * 0.0065) * 0.09;

    ctx.save();
    // Halo luminoso maior atrás da fruta
    const glowGrad = ctx.createRadialGradient(fx, fy, CELL_SIZE * 0.15, fx, fy, CELL_SIZE * 1.45 * pulse);
    glowGrad.addColorStop(0, currentFruit.glow);
    glowGrad.addColorStop(1, "rgba(0, 0, 0, 0)");
    ctx.fillStyle = glowGrad;
    ctx.beginPath();
    ctx.arc(fx, fy, CELL_SIZE * 1.45 * pulse, 0, Math.PI * 2);
    ctx.fill();

    // Fruta ampliada (~1.42x da célula) com leve pulsação
    const fontSize = Math.floor(CELL_SIZE * 1.42 * pulse);
    ctx.font = `${fontSize}px "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", sans-serif`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.shadowColor = "rgba(0, 0, 0, 0.5)";
    ctx.shadowBlur = 10;
    ctx.shadowOffsetY = 3;
    ctx.fillText(currentFruit.emoji, fx, fy + 1);
    ctx.restore();
  }

  function getInterpolatedPositions(interpT) {
    return snake.map((seg, i) => {
      const prev = prevSnake[Math.min(i, prevSnake.length - 1)] || seg;
      const dx = seg.x - prev.x;
      const dy = seg.y - prev.y;

      // Se houve salto de borda (wrap-around), não interpola pela tela inteira
      const wrapped = Math.abs(dx) > 1 || Math.abs(dy) > 1;
      const ix = wrapped ? seg.x : prev.x + dx * interpT;
      const iy = wrapped ? seg.y : prev.y + dy * interpT;

      return {
        x: ix * CELL_SIZE + CELL_SIZE / 2,
        y: iy * CELL_SIZE + CELL_SIZE / 2
      };
    });
  }

  function drawSnake(interpT) {
    if (snake.length === 0) return;

    const centers = getInterpolatedPositions(interpT);

    ctx.save();
    ctx.lineCap = "round";
    ctx.lineJoin = "round";

    // Corpo contínuo e deslizante conectando os segmentos
    for (let i = centers.length - 1; i > 0; i--) {
      const a = centers[i];
      const b = centers[i - 1];
      const dist = Math.hypot(b.x - a.x, b.y - a.y);

      if (dist < CELL_SIZE * 1.8) {
        const t = i / Math.max(1, centers.length - 1);
        const thickness = CELL_SIZE * (0.88 - t * 0.28);
        ctx.strokeStyle = i % 2 === 0 ? "#22c55e" : "#16a34a";
        ctx.lineWidth = thickness;
        ctx.beginPath();
        ctx.moveTo(a.x, a.y);
        ctx.lineTo(b.x, b.y);
        ctx.stroke();
      }
    }

    // Nós arredondados para afilamento suave até a cauda
    for (let i = centers.length - 1; i >= 1; i--) {
      const c = centers[i];
      const t = i / Math.max(1, centers.length - 1);
      const radius = CELL_SIZE * (0.44 - t * 0.14);
      ctx.fillStyle = i % 2 === 0 ? "#22c55e" : "#16a34a";
      ctx.beginPath();
      ctx.arc(c.x, c.y, radius, 0, Math.PI * 2);
      ctx.fill();
    }

    // Cabeça arredondada
    const head = centers[0];
    const headRadius = CELL_SIZE * 0.51;

    ctx.shadowColor = "rgba(74, 222, 128, 0.38)";
    ctx.shadowBlur = 12;
    ctx.fillStyle = "#4ade80";
    ctx.beginPath();
    ctx.arc(head.x, head.y, headRadius, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;

    // Olhos orientados pelo sentido atual
    const perpX = -dir.y;
    const perpY = dir.x;
    const eyeFwd = headRadius * 0.34;
    const eyeSide = headRadius * 0.44;
    const eyeRadius = Math.max(2.6, CELL_SIZE * 0.12);

    const e1x = head.x + dir.x * eyeFwd + perpX * eyeSide;
    const e1y = head.y + dir.y * eyeFwd + perpY * eyeSide;
    const e2x = head.x + dir.x * eyeFwd - perpX * eyeSide;
    const e2y = head.y + dir.y * eyeFwd - perpY * eyeSide;

    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(e1x, e1y, eyeRadius * 1.15, 0, Math.PI * 2);
    ctx.arc(e2x, e2y, eyeRadius * 1.15, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#052e16";
    ctx.beginPath();
    ctx.arc(e1x + dir.x * 1.1, e1y + dir.y * 1.1, eyeRadius * 0.65, 0, Math.PI * 2);
    ctx.arc(e2x + dir.x * 1.1, e2y + dir.y * 1.1, eyeRadius * 0.65, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
  }

  function drawPointerGuide() {
    if (!pointerTarget || gameOver) return;
    const tx = pointerTarget.x * CELL_SIZE;
    const ty = pointerTarget.y * CELL_SIZE;
    ctx.save();
    ctx.strokeStyle = "rgba(125, 211, 252, 0.45)";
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
    drawSnake(interpT);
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
