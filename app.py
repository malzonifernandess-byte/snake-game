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
    max-width: 540px;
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
    max-width: 540px;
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
    max-width: 540px;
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
    <canvas id="gameCanvas" width="540" height="540"></canvas>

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

  const scoreDisplay = document.getElementById("
