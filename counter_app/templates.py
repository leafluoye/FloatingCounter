import html
import json
import re
from typing import Dict

# 预设现代 CSS 风格模板
PRESET_CSS_TEMPLATES: Dict[str, str] = {
    "极简磨砂": """/* 极简磨砂质感 */
.counter-card {
  border-radius: 18px;
  background: rgba(30, 36, 42, 0.75);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
  padding: 10px 18px;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.counter-title {
  color: #94A3B8;
  font-size: var(--title-font-size);
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}
.counter-value {
  color: #F8FAFC;
  font-weight: 700;
  text-shadow: 0 2px 8px rgba(0, 0, 0, 0.4);
}
.counter-value.is-inc {
  transform: scale(1.15);
  color: #38BDF8;
  transition: transform 0.15s ease-out;
}
.counter-value.is-dec {
  transform: scale(0.9);
  color: #F43F5E;
  transition: transform 0.15s ease-out;
}
.counter-value.is-reset {
  transform: scale(1.05);
  color: #F59E0B;
}
""",
    "赛博霓虹": """/* 赛博朋克霓虹 */
.counter-card {
  border-radius: 12px;
  background: rgba(13, 14, 25, 0.88);
  border: 2px solid #00F0FF;
  box-shadow: 0 0 15px rgba(0, 240, 255, 0.4), inset 0 0 8px rgba(0, 240, 255, 0.15);
  padding: 8px 16px;
}
.counter-title {
  color: #FF007F;
  font-size: var(--title-font-size);
  font-weight: 800;
  letter-spacing: 0.15em;
  text-shadow: 0 0 8px rgba(255, 0, 127, 0.6);
}
.counter-value {
  color: #00F0FF;
  font-weight: 900;
  text-shadow: 0 0 12px #00F0FF, 0 0 24px rgba(0, 240, 255, 0.7);
}
.counter-value.is-inc {
  animation: cyber-flash-inc 0.25s cubic-bezier(0.18, 0.89, 0.32, 1.28);
}
@keyframes cyber-flash-inc {
  0% { transform: scale(1); filter: brightness(1); }
  50% { transform: scale(1.22); color: #FFE600; filter: brightness(2) drop-shadow(0 0 12px #FFE600); }
  100% { transform: scale(1); filter: brightness(1); }
}
.counter-value.is-dec {
  animation: cyber-flash-dec 0.25s ease-out;
}
@keyframes cyber-flash-dec {
  0% { transform: scale(1); }
  50% { transform: scale(0.85); color: #FF0055; filter: drop-shadow(0 0 10px #FF0055); }
  100% { transform: scale(1); }
}
""",
    "悬浮胶囊": """/* 极简药丸胶囊 */
.counter-card {
  border-radius: 9999px;
  background: linear-gradient(135deg, rgba(30, 41, 59, 0.9), rgba(15, 23, 42, 0.92));
  border: 1px solid rgba(255, 255, 255, 0.18);
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.3);
  padding: 6px 20px;
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 10px;
}
.counter-title {
  color: #CBD5E1;
  font-size: var(--title-font-size);
  font-weight: 500;
  margin-bottom: 0;
}
.counter-value {
  color: #38BDF8;
  font-weight: 800;
}
.counter-value.is-inc {
  transform: translateY(-2px);
  color: #4ADE80;
  transition: transform 0.12s ease-out;
}
.counter-value.is-dec {
  transform: translateY(2px);
  color: #F87171;
  transition: transform 0.12s ease-out;
}
""",
    "复古像素": """/* ===== 1. 字体资源 ===== */
@import url('https://cdn.jsdelivr.net/npm/@fontsource/fusion-pixel-12px-proportional-sc@5.3.0/index.min.css');
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Silkscreen:wght@400;700&display=swap');

@font-face {
  font-family: 'Zpix';
  src: url('https://github.com/SolidZORO/zpix-pixel-font/releases/latest/download/zpix.woff2') format('woff2');
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

/* ===== 2. 复古街机像素 ===== */
.counter-card {
  --px-font-title: 'Zpix', 'Fusion Pixel 12px Proportional SC', 'Press Start 2P', monospace;
  --px-font-num:   'Silkscreen', 'Fusion Pixel 12px Proportional SC', 'Press Start 2P', monospace;

  border-radius: 4px;
  background: #181425;
  border: 3px solid #FEE761;
  box-shadow: 4px 4px 0px #63337C;
  padding: 8px 14px;

  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 0;

  font-family: var(--px-font-title);
  font-size: var(--title-font-size);
  font-synthesis: none;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: none;
  text-rendering: optimizeSpeed;
  image-rendering: pixelated;
}

.counter-title {
  color: #FEE761;
  font-family: var(--px-font-title);
  font-size: max(12px, var(--title-font-size));
  line-height: 1.25;
  letter-spacing: 0;
  margin-bottom: -2px;

  /* 关键：整像素右移，补偿像素字体不对称的左右留白 */
  transform: translateX(5px);
}

.counter-value {
  color: #38B764;
  font-family: var(--px-font-num);
  font-weight: 700;
  line-height: 1.25;
  text-shadow: 2px 2px 0px #262B44;
}

.counter-value.is-inc {
  color: #E43B44;
}
.counter-value.is-dec {
  color: #0099DB;
}
""",
    "漫画": '.counter-card {\n  position: relative;\n  display: inline-flex;\n  flex-direction: column;\n  align-items: center;\n  justify-content: center;\n  gap: 0.18em;\n  box-sizing: border-box;\n  width: fit-content;\n  min-width: 96px;\n  max-width: 100%;\n  padding: 0.36em 0.85em 0.3em;\n  margin: 8px;\n  background: var(--bg-color, #fffdf2);\n  background-image:\n    radial-gradient(circle at 22% 18%, rgba(255, 230, 0, 0.35) 0%, transparent 55%),\n    linear-gradient(160deg, rgba(255, 255, 255, 0.85) 0%, rgba(255, 255, 255, 0) 60%);\n  color: var(--fg-color, #141414);\n  border: 4px solid #101010;\n  border-radius: 18px 14px 20px 16px / 16px 20px 14px 18px;\n  box-shadow:\n    6px 6px 0 0 #101010,\n    10px 10px 0 -2px rgba(16, 16, 16, 0.22),\n    inset 0 0 0 3px rgba(255, 255, 255, 0.7);\n  opacity: var(--opacity, 1);\n  transform: rotate(-1.5deg);\n  transform-origin: 50% 60%;\n  isolation: isolate;\n  overflow: hidden;\n  font-family: "Comic Sans MS", "Chalkboard SE", "Comic Neue", "Impact", "Arial Black", sans-serif;\n  -webkit-font-smoothing: antialiased;\n  transition: transform 0.18s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.18s ease;\n}\n\n/* 漫画网点（半调）纹理层 */\n.counter-card::before {\n  content: "";\n  position: absolute;\n  inset: 0;\n  border-radius: inherit;\n  background-image: radial-gradient(rgba(16, 16, 16, 0.22) 1.5px, transparent 1.6px);\n  background-size: 8px 8px;\n  background-position: 0 0;\n  -webkit-mask-image: linear-gradient(135deg, #000 0%, transparent 68%);\n  mask-image: linear-gradient(135deg, #000 0%, transparent 68%);\n  pointer-events: none;\n  z-index: 0;\n}\n\n\n\n.counter-title {\n  position: relative;\n  z-index: 2;\n  display: block;\n  max-width: 100%;\n  padding: 0.12em 0.55em 0.16em;\n  font-size: var(--title-font-size, 13px);\n  font-weight: 900;\n  line-height: 1.15;\n  letter-spacing: 0.08em;\n  text-transform: uppercase;\n  text-align: center;\n  white-space: nowrap;\n  overflow: hidden;\n  text-overflow: ellipsis;\n  color: #fffdf2;\n  background: #101010;\n  border-radius: 999px;\n  transform: rotate(1.5deg);\n  box-shadow: 2px 2px 0 0 rgba(255, 230, 0, 0.95);\n}\n\n.counter-value {\n  position: relative;\n  z-index: 2;\n  display: block;\n  font-family: "Impact", "Arial Black", "Comic Sans MS", sans-serif;\n  font-size: var(--font-size, 46px);\n  font-weight: 900;\n  line-height: 1;\n  letter-spacing: 0.02em;\n  font-variant-numeric: tabular-nums;\n  color: var(--fg-color, #141414);\n  text-shadow:\n    -2px -2px 0 #101010,\n    2px -2px 0 #101010,\n    -2px 2px 0 #101010,\n    2px 2px 0 #101010,\n    0 -2px 0 #101010,\n    0 2px 0 #101010,\n    -2px 0 0 #101010,\n    2px 0 0 #101010,\n    0 5px 0 rgba(16, 16, 16, 0.28);\n  transform-origin: 50% 65%;\n  will-change: transform;\n}\n\n/* ===== 悬停微交互 ===== */\n.counter-card:hover {\n  transform: rotate(0deg) scale(1.03);\n  box-shadow:\n    7px 8px 0 0 #101010,\n    12px 13px 0 -2px rgba(16, 16, 16, 0.24),\n    inset 0 0 0 3px rgba(255, 255, 255, 0.75);\n}\n\n/* ===== 数值增加：漫画爆炸弹跳 ===== */\n@keyframes comic-pop {\n  0%   { transform: scale(1) rotate(0deg); }\n  28%  { transform: scale(1.5) rotate(-7deg); }\n  50%  { transform: scale(0.88) rotate(4deg); }\n  72%  { transform: scale(1.16) rotate(-2deg); }\n  100% { transform: scale(1) rotate(0deg); }\n}\n\n@keyframes comic-inc-color {\n  0%   { color: var(--fg-color, #141414); filter: drop-shadow(0 0 0 rgba(34, 197, 94, 0)); }\n  25%  { color: #16c96a; filter: drop-shadow(0 0 10px rgba(34, 197, 94, 0.9)); }\n  100% { color: var(--fg-color, #141414); filter: drop-shadow(0 0 0 rgba(34, 197, 94, 0)); }\n}\n\n.counter-value.is-inc {\n  animation:\n    comic-pop 300ms cubic-bezier(0.22, 1.4, 0.36, 1) both,\n    comic-inc-color 300ms ease-out both;\n}\n\n/* ===== 数值减少：下沉压缩变红 ===== */\n@keyframes comic-sink {\n  0%   { transform: scale(1) translateY(0) rotate(0deg); }\n  35%  { transform: scale(0.68, 0.82) translateY(6px) rotate(5deg); }\n  68%  { transform: scale(1.06, 0.94) translateY(1px) rotate(-2deg); }\n  100% { transform: scale(1) translateY(0) rotate(0deg); }\n}\n\n@keyframes comic-dec-color {\n  0%   { color: var(--fg-color, #141414); filter: drop-shadow(0 0 0 rgba(239, 68, 68, 0)); }\n  35%  { color: #ef4444; filter: drop-shadow(0 0 9px rgba(239, 68, 68, 0.85)); }\n  100% { color: var(--fg-color, #141414); filter: drop-shadow(0 0 0 rgba(239, 68, 68, 0)); }\n}\n\n.counter-value.is-dec {\n  animation:\n    comic-sink 300ms cubic-bezier(0.4, 0, 0.3, 1) both,\n    comic-dec-color 300ms ease-out both;\n}\n\n/* ===== 重置归零：抖动闪烁 ===== */\n@keyframes comic-reset {\n  0%   { transform: scale(1) rotate(0deg); opacity: 1; }\n  18%  { transform: scale(1.32) rotate(-11deg); opacity: 0.25; }\n  38%  { transform: scale(0.82) rotate(9deg); opacity: 1; }\n  58%  { transform: scale(1.18) rotate(-5deg); opacity: 0.35; }\n  78%  { transform: scale(0.94) rotate(3deg); opacity: 1; }\n  100% { transform: scale(1) rotate(0deg); opacity: 1; }\n}\n\n@keyframes comic-reset-color {\n  0%   { color: var(--fg-color, #141414); }\n  30%  { color: #ffd400; }\n  65%  { color: #ff8a00; }\n  100% { color: var(--fg-color, #141414); }\n}\n\n.counter-value.is-reset {\n  animation:\n    comic-reset 300ms cubic-bezier(0.36, 0.9, 0.3, 1) both,\n    comic-reset-color 300ms ease-in-out both;\n}\n\n@media (prefers-reduced-motion: reduce) {\n  .counter-card,\n  .counter-value {\n    animation: none !important;\n    transition: none !important;\n  }\n}',
    "惊爆价": '.counter-card {\n  position: relative;\n  display: flex;\n  flex-direction: column;\n  align-items: center;\n  justify-content: center;\n  gap: 0.04em;\n  box-sizing: border-box;\n\n  /* 尺寸完全由内容撑开 */\n  width: fit-content;\n  height: fit-content;\n  min-width: 2.6em;\n  min-height: 1.8em;\n  padding: 0.42em 0.78em;\n\n  /* 仅作为 em 基准，让 padding / 光晕 / 留白跟随数字字号 */\n  font-size: var(--font-size, 40px);\n  font-family: "Impact", "Arial Black", "Microsoft YaHei", sans-serif;\n  isolation: isolate;\n\n  background: transparent !important;\n  background-color: transparent !important;\n  background-image: none !important;\n  border: 0 none !important;\n  box-shadow: none !important;\n  outline: 0 !important;\n\n  filter: drop-shadow(0 0.08em 0.12em rgba(0, 0, 0, .4));\n  transform: rotate(-3deg);\n  animation:\n    cardBeat 2.6s ease-in-out infinite,\n    starGlow 1.6s ease-in-out infinite;\n}\n\n/* ---------- 外层：金黄色爆裂星（描边层，留白 7%） ---------- */\n.counter-card::before {\n  content: "";\n  position: absolute;\n  inset: 7%;\n  z-index: 0;\n\n  background: linear-gradient(165deg,\n    #fffbc4 0%,\n    #ffe600 34%,\n    #ffb300 70%,\n    #ff8a00 100%);\n\n  clip-path: polygon(\n    50% 0%,\n    59.32% 15.23%,\n    75% 6.7%,\n    75.46% 24.54%,\n    93.3% 25%,\n    84.77% 40.68%,\n    100% 50%,\n    84.77% 59.32%,\n    93.3% 75%,\n    75.46% 75.46%,\n    75% 93.3%,\n    59.32% 84.77%,\n    50% 100%,\n    40.68% 84.77%,\n    25% 93.3%,\n    24.54% 75.46%,\n    6.7% 75%,\n    15.23% 59.32%,\n    0% 50%,\n    15.23% 40.68%,\n    6.7% 25%,\n    24.54% 24.54%,\n    25% 6.7%,\n    40.68% 15.23%\n  );\n}\n\n/* ---------- 内层：正红色爆裂星（主体层，比描边层多缩 1.6% = 描边厚度） ---------- */\n.counter-card::after {\n  content: "";\n  position: absolute;\n  inset: 8.6%;\n  z-index: 1;\n\n  background:\n    radial-gradient(circle at 50% 16%,\n      rgba(255, 255, 255, .55) 0%,\n      rgba(255, 255, 255, 0) 56%),\n    repeating-linear-gradient(-45deg,\n      rgba(255, 255, 255, .085) 0 10px,\n      rgba(255, 255, 255, 0) 10px 20px),\n    linear-gradient(160deg, #ff6a1a 0%, #ff2323 46%, #a80000 100%);\n\n  clip-path: polygon(\n    50% 0%,\n    59.32% 15.23%,\n    75% 6.7%,\n    75.46% 24.54%,\n    93.3% 25%,\n    84.77% 40.68%,\n    100% 50%,\n    84.77% 59.32%,\n    93.3% 75%,\n    75.46% 75.46%,\n    75% 93.3%,\n    59.32% 84.77%,\n    50% 100%,\n    40.68% 84.77%,\n    25% 93.3%,\n    24.54% 75.46%,\n    6.7% 75%,\n    15.23% 59.32%,\n    0% 50%,\n    15.23% 40.68%,\n    6.7% 25%,\n    24.54% 24.54%,\n    25% 6.7%,\n    40.68% 15.23%\n  );\n}\n\n/* ---------- 文字层 ---------- */\n.counter-title,\n.counter-value {\n  position: relative;\n  z-index: 2;\n}\n\n.counter-title {\n  /* 标题字号 = 用户设定值，绝对 px，变化时内容尺寸随之改变 */\n  font-size: var(--title-font-size, 14px);\n  font-weight: 900;\n  line-height: 1.15;\n  letter-spacing: .08em;\n  text-align: center;\n  color: #fff8b0;\n  white-space: nowrap;\n  transform: skewX(-8deg);\n  text-shadow:\n    0 1px 0 #ff9d00,\n    0 2px 0 #c50000,\n    0 3px 6px rgba(0, 0, 0, .45),\n    0 0 14px rgba(255, 235, 0, .9);\n}\n\n.counter-value {\n  /* 数字字号 = 用户设定值，绝对 px */\n  font-size: var(--font-size, 40px);\n  font-weight: 900;\n  line-height: .95;\n  letter-spacing: -.02em;\n  white-space: nowrap;\n  transform: rotate(-3deg);\n\n  background: linear-gradient(180deg,\n    #ffffff 0%,\n    #fff36b 38%,\n    #ffc400 72%,\n    #ff8a00 100%);\n  -webkit-background-clip: text;\n  background-clip: text;\n  -webkit-text-fill-color: transparent;\n  color: #ffe600;\n  -webkit-text-stroke: 0.05em #8f0000;\n\n  filter:\n    drop-shadow(0 0.04em 0 #7a0000)\n    drop-shadow(0 0 0.08em rgba(255, 240, 0, .55));\n}\n\n/* ===== 增加：与减少同一套光效逻辑（单阴影 + brightness） ===== */\n@keyframes popInc {\n  0% {\n    transform: rotate(-3deg) scale(1);\n    filter:\n      drop-shadow(0 0.04em 0 #7a0000)\n      drop-shadow(0 0 0.08em rgba(255, 240, 0, .55));\n  }\n  35% {\n    transform: rotate(4deg) scale(1.28);\n    filter:\n      drop-shadow(0 0.03em 0 #c78a00)\n      brightness(1.12);\n  }\n  62% {\n    transform: rotate(-6deg) scale(.96);\n  }\n  100% {\n    transform: rotate(-3deg) scale(1);\n    filter:\n      drop-shadow(0 0.04em 0 #7a0000)\n      drop-shadow(0 0 0.08em rgba(255, 240, 0, .55));\n  }\n}\n\n.counter-value.is-inc {\n  animation: popInc .3s cubic-bezier(.2, 1.7, .4, 1) both;\n}\n\n/* ===== 减少：与增加同一套光效逻辑，方向相反、色调转冷 ===== */\n@keyframes dropDec {\n  0% {\n    transform: translateY(0) rotate(-3deg) scale(1);\n    filter:\n      drop-shadow(0 0.04em 0 #7a0000)\n      drop-shadow(0 0 0.08em rgba(255, 240, 0, .55));\n  }\n  42% {\n    transform: translateY(0.12em) rotate(-3deg) scale(.78);\n    filter:\n      drop-shadow(0 0.03em 0 #00295c)\n      brightness(.9);\n  }\n  74% {\n    transform: translateY(-0.04em) rotate(-3deg) scale(1.03);\n  }\n  100% {\n    transform: translateY(0) rotate(-3deg) scale(1);\n    filter:\n      drop-shadow(0 0.04em 0 #7a0000)\n      drop-shadow(0 0 0.08em rgba(255, 240, 0, .55));\n  }\n}\n\n.counter-value.is-dec {\n  background: linear-gradient(180deg,\n    #f2fbff 0%,\n    #8fdcff 40%,\n    #2a7cff 100%);\n  -webkit-background-clip: text;\n  background-clip: text;\n  -webkit-text-fill-color: transparent;\n  -webkit-text-stroke-color: #002f7a;\n  animation: dropDec .3s ease-out both;\n}\n\n/* ===== 重置：同样收敛 ===== */\n@keyframes spinReset {\n  0% {\n    transform: rotate(-3deg) scale(1);\n    filter:\n      drop-shadow(0 0.04em 0 #7a0000)\n      drop-shadow(0 0 0.08em rgba(255, 240, 0, .55));\n  }\n  50% {\n    transform: rotate(357deg) scale(1.22);\n    filter:\n      drop-shadow(0 0.03em 0 #7a0000)\n      brightness(1.15);\n  }\n  100% {\n    transform: rotate(-3deg) scale(1);\n    filter:\n      drop-shadow(0 0.04em 0 #7a0000)\n      drop-shadow(0 0 0.08em rgba(255, 240, 0, .55));\n  }\n}\n\n.counter-value.is-reset {\n  animation: spinReset .3s ease-in-out both;\n}\n\n/* ===== 卡片心跳：幅度收小 ===== */\n@keyframes cardBeat {\n  0%, 100% {\n    transform: rotate(-3deg) scale(1);\n  }\n  50% {\n    transform: rotate(-1.6deg) scale(1.02);\n  }\n}\n\n/* ===== 星形轮廓光晕：em 单位，随数字字号缩放 ===== */\n@keyframes starGlow {\n  0%, 100% {\n    filter:\n      drop-shadow(0 0.08em 0.12em rgba(0, 0, 0, .40))\n      drop-shadow(0 0 0.08em rgba(255, 190, 0, .40));\n  }\n  50% {\n    filter:\n      drop-shadow(0 0.08em 0.14em rgba(0, 0, 0, .45))\n      drop-shadow(0 0 0.16em rgba(255, 225, 0, .70));\n  }\n}\n\n/* ===== 尊重系统减少动效偏好 ===== */\n@media (prefers-reduced-motion: reduce) {\n  .counter-card,\n  .counter-value.is-inc,\n  .counter-value.is-dec,\n  .counter-value.is-reset {\n    animation: none !important;\n  }\n',
}


def get_ai_css_prompt_doc() -> str:
    return """【桌面悬浮计数器 - AI 自定义 CSS 规范说明文档】

你正在为 Windows 桌面悬浮计数器设计样式。请只输出纯 CSS 代码，不要包含 ```css ``` 代码块以外的内容，不要包含 <html>、<body> 或任何 HTML 标签。

### 1. HTML 结构契约
```html
<div class="counter-card">
  <div class="counter-title">计数器名称</div>
  <div class="counter-value">0</div>
</div>
```

### 2. 类名与作用
- `.counter-card`: 计数器卡片外层容器。必须保证背景半透明或带背景色（透明画布上默认看不到白色背景以外的区域）。建议设置 border-radius、background、border、box-shadow、padding 等。
- `.counter-title`: 标题文字元素（用户隐藏标题时该元素会隐藏）。
- `.counter-value`: 数字文本元素。字号通常默认较大。

### 3. 数值动画状态类（数值发生变化时自动添加，300ms 后自动移除）
- `.counter-value.is-inc`: 数字增加（+1）时触发。建议写弹跳、放大、荧光渐变动效。
- `.counter-value.is-dec`: 数字减少（-1）时触发。建议写下沉、缩小、变红动效。
- `.counter-value.is-reset`: 数字重置归零时触发。

### 4. 系统注入的 CSS 变量（可选择使用或自由覆盖）
- `var(--bg-color)`: 当前设置面板中的背景色 hex
- `var(--fg-color)`: 当前设置面板中的前景色 hex
- `var(--font-size)`: 数字字体大小（带 px）
- `var(--title-font-size)`: 标题字体大小（带 px）
- `var(--opacity)`: 整体透明度小数（0.1 ~ 1.0）

### 5. 注意事项
1. 窗口支持逐像素透明，请避免给 html/body 写实色背景。
2. 保持布局紧凑居中，支持自适应宽度。
3. 支持使用现代 CSS 特性：@keyframes、backdrop-filter、linear-gradient、flex/grid 等。
"""


def sanitize_css(css_text: str) -> str:
    """防止 </style> 标签提前闭合导致 XSS 或页面结构破坏"""
    if not css_text:
        return ""
    return re.sub(r"</\s*style", "<\\/style", css_text, flags=re.IGNORECASE)


def build_counter_html(
    title: str,
    value: int,
    show_title: bool,
    bg_color: str,
    fg_color: str,
    font_size: int,
    opacity: float,
    enable_custom_css: bool,
    custom_css: str,
    title_font_size: int = 12,
) -> str:
    title_display = "block" if show_title else "none"
    safe_title = html.escape(str(title))
    safe_bg = html.escape(str(bg_color))
    safe_fg = html.escape(str(fg_color))
    active_custom_css = sanitize_css(custom_css) if enable_custom_css else ""

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <style>
    :root {{
      --bg-color: {safe_bg};
      --fg-color: {safe_fg};
      --font-size: {int(font_size)}px;
      --title-font-size: {int(title_font_size)}px;
      --opacity: {float(opacity)};
    }}
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      user-select: none;
      -webkit-user-select: none;
    }}
    html, body {{
      width: 100%;
      height: 100%;
      background: transparent !important;
      overflow: hidden;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Microsoft YaHei", sans-serif;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .counter-card {{
      background: var(--bg-color);
      opacity: var(--opacity);
      color: var(--fg-color);
      border-radius: 12px;
      padding: 8px 16px;
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-width: 70px;
      cursor: move;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.25);
    }}
    .counter-title {{
      font-size: var(--title-font-size);
      opacity: 0.85;
      margin-bottom: 2px;
      display: {title_display};
      pointer-events: none;
    }}
    .counter-value {{
      font-size: var(--font-size);
      font-weight: bold;
      line-height: 1.1;
      display: inline-block;
      pointer-events: auto;
      cursor: pointer;
    }}
    .counter-edit-input {{
      font-size: var(--font-size);
      font-weight: bold;
      font-family: inherit;
      color: var(--fg-color);
      background: rgba(0, 0, 0, 0.35);
      border: 1px solid rgba(255, 255, 255, 0.45);
      border-radius: 6px;
      text-align: center;
      width: 4.5ch;
      min-width: 72px;
      outline: none;
      padding: 0 4px;
    }}
  </style>
  <style id="user-custom-style">
{active_custom_css}
  </style>
</head>
<body>
  <div class="counter-card" id="card">
    <div class="counter-title" id="title">{safe_title}</div>
    <div class="counter-value" id="value">{int(value)}</div>
  </div>

  <script>
    const card = document.getElementById('card');
    const titleEl = document.getElementById('title');
    const valueEl = document.getElementById('value');
    const styleEl = document.getElementById('user-custom-style');

    let isDragging = false;
    let isEditing = false;
    let dragStartPos = null;
    let animTimer = null;

    window.addEventListener('contextmenu', (e) => {{
      e.preventDefault();
      if (window.pywebview && window.pywebview.api) {{
        window.pywebview.api.on_context_menu(e.screenX, e.screenY);
      }}
    }});

    card.addEventListener('pointerdown', (e) => {{
      if (isEditing || e.button !== 0) return;
      isDragging = false;
      dragStartPos = {{ x: e.screenX, y: e.screenY }};
      if (window.pywebview && window.pywebview.api) {{
        window.pywebview.api.on_mouse_down(e.screenX, e.screenY);
      }}
    }});

    card.addEventListener('pointermove', (e) => {{
      if (isEditing || !dragStartPos) return;
      if (!isDragging) {{
        const dx = e.screenX - dragStartPos.x;
        const dy = e.screenY - dragStartPos.y;
        if (Math.abs(dx) > 3 || Math.abs(dy) > 3) {{
          isDragging = true;
          try {{ card.setPointerCapture(e.pointerId); }} catch (_) {{}}
        }}
      }}
      if (isDragging && window.pywebview && window.pywebview.api) {{
        window.pywebview.api.on_mouse_drag(e.screenX, e.screenY);
      }}
    }});

    const endDrag = (e) => {{
      dragStartPos = null;
      if (!isDragging) return;
      isDragging = false;
      try {{ card.releasePointerCapture(e.pointerId); }} catch (_) {{}}
      if (window.pywebview && window.pywebview.api) {{
        window.pywebview.api.on_mouse_up(e.screenX, e.screenY);
      }}
    }};
    card.addEventListener('pointerup', endDrag);
    card.addEventListener('pointercancel', endDrag);

    window.startInlineEdit = function() {{
      if (isEditing) return;
      isEditing = true;
      isDragging = false;
      dragStartPos = null;
      if (window.pywebview && window.pywebview.api && window.pywebview.api.activate_window) {{
        try {{ window.pywebview.api.activate_window(); }} catch (_) {{}}
      }}
      const currentText = valueEl.innerText.trim();
      const input = document.createElement('input');
      input.type = 'text';
      input.className = 'counter-edit-input';
      input.value = currentText;
      input.style.width = Math.max(4.5, currentText.length + 1.5) + 'ch';
      valueEl.style.display = 'none';
      card.appendChild(input);
      syncContentSize();

      let allowBlur = false;
      setTimeout(() => {{
        input.focus();
        input.select();
        setTimeout(() => {{ allowBlur = true; }}, 180);
      }}, 25);

      let finished = false;
      const finish = (save) => {{
        if (finished) return;
        finished = true;
        const raw = input.value.trim();
        input.remove();
        valueEl.style.display = 'inline-block';
        isEditing = false;
        if (save && /^-?\\d+$/.test(raw)) {{
          const parsed = parseInt(raw, 10);
          valueEl.innerText = parsed;
          if (window.pywebview && window.pywebview.api) {{
            window.pywebview.api.commit_value(parsed);
          }}
        }}
        syncContentSize();
      }};

      input.addEventListener('pointerdown', (ev) => ev.stopPropagation());
      input.addEventListener('dblclick', (ev) => ev.stopPropagation());
      input.addEventListener('keydown', (ev) => {{
        if (ev.key === 'Enter') {{
          ev.preventDefault();
          finish(true);
        }} else if (ev.key === 'Escape') {{
          ev.preventDefault();
          finish(false);
        }}
      }});
      input.addEventListener('blur', () => {{
        if (!allowBlur) {{
          input.focus();
          return;
        }}
        finish(true);
      }});
    }};

    card.addEventListener('dblclick', (e) => {{
      if (isEditing) return;
      e.preventDefault();
      e.stopPropagation();
      window.startInlineEdit();
    }});

    window.updateValue = function(newVal, changeType) {{
      if (isEditing) return;
      valueEl.innerText = newVal;
      if (animTimer) {{
        clearTimeout(animTimer);
        animTimer = null;
      }}
      valueEl.classList.remove('is-inc', 'is-dec', 'is-reset');
      if (changeType) {{
        void valueEl.offsetWidth;
        valueEl.classList.add('is-' + changeType);
        animTimer = setTimeout(() => {{
          valueEl.classList.remove('is-' + changeType);
          animTimer = null;
        }}, 300);
      }}
      syncContentSize();
    }};

    window.updateMetadata = function(titleText, showTitle) {{
      titleEl.innerText = titleText;
      titleEl.style.display = showTitle ? 'block' : 'none';
      syncContentSize();
    }};

    window.updateStyleVars = function(vars, customCss, enableCustom) {{
      for (const [k, v] of Object.entries(vars)) {{
        document.documentElement.style.setProperty(k, v);
      }}
      if (styleEl) {{
        styleEl.textContent = enableCustom ? customCss : '';
      }}
      syncContentSize();
    }};

    function syncContentSize() {{
      requestAnimationFrame(() => {{
        // 临时解除 max-width 与截断限制，测量标题和数字完全展开时的自然宽度，防止 Flex 父级收缩与动画阶段性压缩
        const prevCardMaxW = card.style.getPropertyValue('max-width');
        const prevCardMaxWPrio = card.style.getPropertyPriority('max-width');
        const prevCardW = card.style.getPropertyValue('width');
        const prevCardWPrio = card.style.getPropertyPriority('width');
        const prevCardShrink = card.style.getPropertyValue('flex-shrink');
        const prevCardShrinkPrio = card.style.getPropertyPriority('flex-shrink');
        const prevTitleMaxW = titleEl.style.getPropertyValue('max-width');
        const prevTitleMaxWPrio = titleEl.style.getPropertyPriority('max-width');
        const prevTitleWrap = titleEl.style.getPropertyValue('white-space');
        const prevTitleWrapPrio = titleEl.style.getPropertyPriority('white-space');
        const prevValMaxW = valueEl.style.getPropertyValue('max-width');
        const prevValMaxWPrio = valueEl.style.getPropertyPriority('max-width');
        const prevValWrap = valueEl.style.getPropertyValue('white-space');
        const prevValWrapPrio = valueEl.style.getPropertyPriority('white-space');

        card.style.setProperty('max-width', 'none', 'important');
        card.style.setProperty('width', 'max-content', 'important');
        card.style.setProperty('flex-shrink', '0', 'important');
        titleEl.style.setProperty('max-width', 'none', 'important');
        titleEl.style.setProperty('white-space', 'nowrap', 'important');
        valueEl.style.setProperty('max-width', 'none', 'important');
        valueEl.style.setProperty('white-space', 'nowrap', 'important');

        const rect = card.getBoundingClientRect();
        const naturalW = Math.max(rect.width, card.offsetWidth || 0, card.scrollWidth || 0);
        const naturalH = Math.max(rect.height, card.offsetHeight || 0, card.scrollHeight || 0);

        if (prevCardMaxW) card.style.setProperty('max-width', prevCardMaxW, prevCardMaxWPrio);
        else card.style.removeProperty('max-width');
        if (prevCardW) card.style.setProperty('width', prevCardW, prevCardWPrio);
        else card.style.removeProperty('width');
        if (prevCardShrink) card.style.setProperty('flex-shrink', prevCardShrink, prevCardShrinkPrio);
        else card.style.removeProperty('flex-shrink');
        if (prevTitleMaxW) titleEl.style.setProperty('max-width', prevTitleMaxW, prevTitleMaxWPrio);
        else titleEl.style.removeProperty('max-width');
        if (prevTitleWrap) titleEl.style.setProperty('white-space', prevTitleWrap, prevTitleWrapPrio);
        else titleEl.style.removeProperty('white-space');
        if (prevValMaxW) valueEl.style.setProperty('max-width', prevValMaxW, prevValMaxWPrio);
        else valueEl.style.removeProperty('max-width');
        if (prevValWrap) valueEl.style.setProperty('white-space', prevValWrap, prevValWrapPrio);
        else valueEl.style.removeProperty('white-space');

        // 动态解析 box-shadow 以预留足够的透明边距，防止阴影被窗口边界截断产生方框感
        let maxShadow = 0;
        try {{
          const style = window.getComputedStyle(card);
          const shadow = style.boxShadow;
          if (shadow && shadow !== 'none') {{
            // 正则匹配所有阴影层：rgba?(...) x y blur spread
            const parts = shadow.split(/,(?![^\\(]*\\))/);
            parts.forEach(s => {{
              const m = s.match(/(-?\\d+(?:\\.\\d+)?px)\\s+(-?\\d+(?:\\.\\d+)?px)\\s+(\\d+(?:\\.\\d+)?px)(?:\\s+(\\d+(?:\\.\\d+)?px))?/);
              if (m) {{
                const x = Math.abs(parseFloat(m[1]));
                const y = Math.abs(parseFloat(m[2]));
                const blur = parseFloat(m[3]);
                const spread = m[4] ? parseFloat(m[4]) : 0;
                // 阴影影响范围公式：|offset| + spread + blur * 1.5 (1.5倍 blur 保证 alpha 衰减到几乎为0)
                const extent = Math.max(x, y) + spread + (blur * 1.5);
                if (extent > maxShadow) maxShadow = extent;
              }}
            }});
          }}
        }} catch (e) {{}}

        const margin = Math.ceil(maxShadow) + 8; // 额外加 8px 缓冲
        const w = Math.ceil(naturalW + margin * 2);
        const h = Math.ceil(naturalH + margin * 2);
        
        if (window.pywebview && window.pywebview.api) {{
          window.pywebview.api.on_size_change(w, h);
        }}
      }});
    }}
    window.syncContentSize = syncContentSize;

    window.addEventListener('pywebviewready', () => {{
      setTimeout(syncContentSize, 30);
      setTimeout(syncContentSize, 200);
    }});
    window.addEventListener('DOMContentLoaded', () => {{
      setTimeout(syncContentSize, 60);
      if (document.fonts && document.fonts.ready) {{
        document.fonts.ready.then(() => syncContentSize());
      }}
    }});
  </script>
</body>
</html>
"""


def build_obs_counter_html(
    counter_id: str,
    title: str = "",
    value: int = 0,
    show_title: bool = True,
    bg_color: str = "#2B3238",
    fg_color: str = "#C9D4DC",
    font_size: int = 36,
    opacity: float = 0.90,
    enable_custom_css: bool = False,
    custom_css: str = "",
    title_font_size: int = 12,
    found: bool = True,
) -> str:
    title_display = "block" if show_title else "none"
    safe_title = html.escape(str(title))
    safe_bg = html.escape(str(bg_color))
    safe_fg = html.escape(str(fg_color))
    active_custom_css = sanitize_css(custom_css) if enable_custom_css else ""
    card_cls = "counter-card" if found else "counter-card is-missing"
    js_counter_id = json.dumps(str(counter_id))

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <style>
    :root {{
      --bg-color: {safe_bg};
      --fg-color: {safe_fg};
      --font-size: {int(font_size)}px;
      --title-font-size: {int(title_font_size)}px;
      --opacity: {float(opacity)};
    }}
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      user-select: none;
      -webkit-user-select: none;
    }}
    html, body {{
      width: 100%;
      height: 100%;
      background: transparent !important;
      overflow: hidden;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Microsoft YaHei", sans-serif;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .counter-card {{
      background: var(--bg-color);
      opacity: var(--opacity);
      color: var(--fg-color);
      border-radius: 12px;
      padding: 8px 16px;
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-width: 70px;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.25);
    }}
    .counter-card.is-missing {{
      display: none !important;
    }}
    .counter-title {{
      font-size: var(--title-font-size);
      opacity: 0.85;
      margin-bottom: 2px;
      display: {title_display};
    }}
    .counter-value {{
      font-size: var(--font-size);
      font-weight: bold;
      line-height: 1.1;
      display: inline-block;
    }}
  </style>
  <style id="user-custom-style">
{active_custom_css}
  </style>
</head>
<body>
  <div class="{card_cls}" id="card">
    <div class="counter-title" id="title">{safe_title}</div>
    <div class="counter-value" id="value">{int(value)}</div>
  </div>

  <script>
    const COUNTER_ID = {js_counter_id};
    const card = document.getElementById('card');
    const titleEl = document.getElementById('title');
    const valueEl = document.getElementById('value');
    const styleEl = document.getElementById('user-custom-style');

    let currentValue = {int(value)};
    let animTimer = null;

    function triggerValueAnim(changeType) {{
      if (animTimer) {{
        clearTimeout(animTimer);
        animTimer = null;
      }}
      valueEl.classList.remove('is-inc', 'is-dec', 'is-reset');
      if (changeType) {{
        void valueEl.offsetWidth;
        valueEl.classList.add('is-' + changeType);
        animTimer = setTimeout(() => {{
          valueEl.classList.remove('is-' + changeType);
          animTimer = null;
        }}, 300);
      }}
    }}

    function applyState(data) {{
      if (!data || data.found === false) {{
        card.classList.add('is-missing');
        return;
      }}
      card.classList.remove('is-missing');

      const rootStyle = document.documentElement.style;
      rootStyle.setProperty('--bg-color', String(data.bg_color || '#2B3238'));
      rootStyle.setProperty('--fg-color', String(data.fg_color || '#C9D4DC'));
      rootStyle.setProperty('--font-size', parseInt(data.font_size || 36, 10) + 'px');
      rootStyle.setProperty('--title-font-size', parseInt(data.title_font_size || 12, 10) + 'px');
      rootStyle.setProperty('--opacity', String(data.opacity ?? 0.9));

      if (styleEl) {{
        styleEl.textContent = data.enable_custom_css ? (data.custom_css || '') : '';
      }}

      titleEl.innerText = data.name ?? '';
      titleEl.style.display = data.show_title ? 'block' : 'none';

      const newVal = parseInt(data.value ?? 0, 10);
      let changeType = data.change_type || '';
      if (!changeType && !Number.isNaN(newVal) && newVal !== currentValue) {{
        changeType = newVal > currentValue ? 'inc' : 'dec';
      }}
      if (!Number.isNaN(newVal)) {{
        currentValue = newVal;
        valueEl.innerText = newVal;
      }}
      if (changeType) {{
        triggerValueAnim(changeType);
      }}
    }}

    function connectEvents() {{
      const es = new EventSource('/events/' + encodeURIComponent(COUNTER_ID));
      es.addEventListener('state', (ev) => {{
        try {{
          applyState(JSON.parse(ev.data));
        }} catch (_) {{}}
      }});
    }}

    connectEvents();
  </script>
</body>
</html>
"""
