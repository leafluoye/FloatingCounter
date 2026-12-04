# 桌面悬浮计数器 (Floating Counter)

<p align="center">
  <a href="https://github.com/leafluoye/FloatingCounter/releases"><img src="https://img.shields.io/github/v/release/leafluoye/FloatingCounter?style=flat-square&color=38BDF8" alt="Latest Release"></a>
  <a href="https://github.com/leafluoye/FloatingCounter/releases"><img src="https://img.shields.io/github/downloads/leafluoye/FloatingCounter/total?style=flat-square&color=34D399" alt="Downloads"></a>
  <img src="https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D4?style=flat-square" alt="Platform">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-GPL--3.0-F59E0B?style=flat-square" alt="License"></a>
</p>

<p align="center">
  <b><a href="#-简体中文">简体中文</a></b> | <b><a href="#-english">English</a></b>
</p>

---

## 🇨🇳 简体中文

一款轻量、高颜值的 Windows 桌面悬浮计数与打卡工具，开箱即用、不占任务栏。  
无论是**游戏刷本 / 死亡次数 / 抽卡保底统计**，还是**直播录屏展示、日常学习打卡、按键连招计数、倒计时提醒**，都能轻松胜任。

<p align="center">
  <a href="https://github.com/leafluoye/FloatingCounter/releases/latest">
    <img src="https://img.shields.io/badge/🚀_点击前往下载exe双击即用_Windows_64-bit-0284C7?style=for-the-badge&logo=windows&logoColor=white" alt="Download Executable">
  </a>
</p>

---

### 📸 软件预览与效果演示

#### 🎮 游戏实机演示（《第五人格》加页手记开箱计数，2秒内点击F 10次 计数自动+1）
> 支持在任意游戏全屏或无边框窗口之上透明悬浮，按快捷键或鼠标侧键实时增减数字，完全不干扰游戏操作：

<p align="center">
  <img src="./assets/previews/demo_gameplay.gif" alt="游戏实机开箱演示 GIF" width="600" style="border-radius: 8px; box-shadow: 0 4px 16px rgba(0,0,0,0.3);">
</p>

#### 🎨 预设皮肤动效演示（以「漫画」预设为例）
> 内置「极简磨砂、赛博霓虹、悬浮胶囊、复古像素、漫画、惊爆价」预设皮肤，亦可一键复制 AI 说明文档让 AI 帮你定制专属 CSS 样式与动画：

<p align="center">
  <img src="./assets/previews/comic_preset_demo.gif" alt="漫画预设皮肤动效演示" width="480" style="border-radius: 8px;">
</p>

#### ⚙ 双语现代设置界面
> 提供全局热键录制、长按连发、OBS 浏览器源服务、鼠标穿透与智能自动计数等完整配置功能：

<p align="center">
  <img src="./assets/previews/settings_zh.png" alt="中文设置界面" width="700" style="border-radius: 8px;">
</p>

---

### ✨ 主要亮点

- **完整中英双语**：界面、托盘、右键菜单全量支持中英文，自动跟随系统语言，亦可一键秒级切换。
- **多窗口同时计数**：可同时开启多个悬浮窗，每个窗口独立设置名称、外观、快捷键、倒计时与自动计数规则。
- **游戏友好，防误触**：支持全局快捷键与鼠标侧键；支持按住不连发，亦可按需开启「长按连发」并自定义触发延迟与频率；开启「鼠标穿透」后，点击直接穿透到底层游戏或软件，完全不干扰操作。
- **OBS 本地浏览器源**：内置超轻量 HTTP + SSE 本地服务器，将专属 URL 添加至 OBS 浏览器源即可实现零捕获延迟、完美透明背景与动效同步。
- **高颜值外观 + AI 定制皮肤**：
  - 内置多套配色与预设风格，支持屏幕吸色、字号与透明度调节。
  - 支持自定义 CSS，内置**一键复制 AI 说明文档**——不会写代码也能直接让 AI 帮你生成专属皮肤。
- **智能自动计数与倒计时**：无需手动按快捷键，支持「连按、长按、按键连招、定时循环、倒计时提醒、多窗口联动」等自动规则，还能限定仅在指定游戏或软件内生效；同样支持让 AI 帮忙编写更复杂的自定义规则。
- **绿色轻巧、自动保存**：单文件运行，自动记住窗口位置和当前数字，静驻屏幕右下角托盘。

---

### 🚀 快速开始

#### 1. 运行方式
- **支持系统**：Windows 10 / 11
- **直接启动**：从 [Releases](https://github.com/leafluoye/FloatingCounter/releases) 页面直接下载 `counter.exe`（或 `counter-windows-amd64.zip` 解压），双击运行即可，无需安装。
- 首次启动会自动在同目录生成 `counter_config.json`，用来保存你的计数值和个性化设置。

<details>
<summary><b>🛠️ 开发者：从源码直接运行</b></summary>

```bash
# 1. 克隆本仓库
git clone https://github.com/leafluoye/FloatingCounter.git
cd FloatingCounter

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行程序
python counter.py
```
</details>

#### 2. 基本操作

**在悬浮窗上：**
- **按住拖动**：自由移动位置，松开自动记忆（支持多显示器）。
- **双击数字**：直接输入修改数字，按 `Enter` 确认、`Esc` 取消。
- **鼠标右键**：快速修改数字、归零、显示/隐藏标题、置顶、开启鼠标穿透、切换语言或打开设置。

**在右下角系统托盘图标上：**
- **左键双击**：快速打开设置窗口。
- **鼠标右键**：新建计数窗、一键切换全局鼠标穿透、快速显示/隐藏或重置单个计数器、切换语言、退出程序。

#### 3. 默认快捷键

| 功能 | 默认快捷键 | 说明 |
|---|---|---|
| **计数 +1** | `Ctrl + Alt + ↑` | 默认按住不连发（可开启长按连发） |
| **计数 -1** | `Ctrl + Alt + ↓` | 默认按住不连发（可开启长按连发） |
| **重置归零** | `Ctrl + Alt + 0` | 将当前计数器归零 |
| **锁定 / 解锁鼠标穿透** | `Ctrl + Alt + L` | 一键切换全部计数窗的鼠标穿透状态 |

> 💡 所有快捷键都可以在「设置 → 基础与热键」中点击 **录制** 自由修改，支持键盘单键、组合键、小键盘和鼠标侧键（录制时按 `Esc` 可取消）。

---

### 🎥 OBS 直播与录屏浏览器源

1. 打开「设置 → 基础与热键」，勾选 **启用本地 OBS 浏览器源**（默认端口 `18765`）。
2. 点击 **复制 OBS 链接**（例如 `http://127.0.0.1:18765/counter/c_main`）。
3. 在 OBS Studio 中，点击来源列表的 `+` → 选择 **浏览器 (Browser)**。
4. 将复制的 URL 粘贴到地址栏，设置你需要的宽高（建议宽度 200-400，高度 100-200），点击确定即可。
5. OBS 视图内天然支持透明背景，数字增减时自动同步原生平滑动画。

---

### 🎨 进阶玩法

- **长按连发与频率微调**  
  在「基础与热键」中开启「长按连发」，可自定义长按多长时间开始连发（如 0.4 秒），以及连发间隔（步进 0.01 秒，例如 0.10 秒约 10 次/秒）。
- **用 AI 打造专属皮肤**  
  打开「设置 → 自定义 CSS」，点击 **复制 AI 说明文档** 发给任意 AI，告诉它你想要的风格（例如“复古街机风”、“半透明樱花粉”），把生成的 CSS 粘贴回来即可实时看到效果，还能保存为自己的模板。
- **让计数器自己动起来与倒计时**  
  打开「设置 → 自动计数」，可以从场景预设中一键添加连按、长按、连招、定时 +1 / 倒计时或跨窗口联动；如果有更复杂的玩法，可以在「自定义规则」里复制 AI 文档让 AI 帮你生成脚本。

---

### ❓ 常见问题

**Q：双击启动时弹窗「Windows 已保护你的电脑」(SmartScreen) 怎么办？**  
个人开源未签名 `.exe` 软件首次在 Windows 运行都会有此安全提醒，并非病毒。请点击提示弹窗中的 **「更多信息」 → 点绿色「仍要运行」** 即可。本项目代码全量开源，且在 GitHub 上使用 GitHub Actions 云端自动透明编译生成。

**Q：进游戏后看不到悬浮窗怎么办？**  
独占全屏模式下，Windows 会禁止任何悬浮窗显示在游戏画面之上。建议将游戏显示模式改为 **无边框窗口（Borderless）**；即使在独占全屏下，后台的快捷键、OBS 浏览器源和自动计数依然会正常工作。

**Q：在某些游戏里按快捷键没反应？**  
如果游戏是以管理员身份运行的，普通权限的程序无法监听其中的按键。你可以在设置窗口右上角点击提权提示一键重启，或右键 `counter.exe` 选择 **以管理员身份运行**。

**Q：开启鼠标穿透后点不到悬浮窗，怎么改回来？**  
按下全局穿透快捷键（默认 `Ctrl + Alt + L`）即可一键解锁，也可以在屏幕右下角系统托盘图标上右键关闭穿透。

---

## 🇬🇧 English

A lightweight, aesthetically pleasing desktop floating counter widget for Windows. Zero setup required, operates quietly without cluttering your taskbar.  
Ideal for **gaming dungeon runs, death counters, gacha pull tracking, livestreaming, study streak tracking, combo counting, and countdown timers**.

---

### 📸 Showcase & Preview

#### 🎮 In-Game Gameplay Demo (Identity V Manual Opening Count)
<p align="center">
  <img src="./assets/previews/demo_gameplay.gif" alt="Gameplay Demo GIF" width="600" style="border-radius: 8px;">
</p>

#### 🎨 Preset Skin Animation Demo ("Comic Pop" Preset)
> Includes 6 built-in presets (*Minimal Frost, Cyber Neon, Floating Pill, Retro Pixel, Comic Pop, Burst Sale*) plus one-click AI Spec Guide for custom CSS skins:

<p align="center">
  <img src="./assets/previews/comic_preset_demo.gif" alt="Comic Pop Preset Animation Demo" width="480" style="border-radius: 8px;">
</p>

#### ⚙ Bilingual Settings UI
<p align="center">
  <img src="./assets/previews/settings_en.png" alt="English Settings Window" width="700" style="border-radius: 8px;">
</p>

---

### ✨ Feature Highlights

- **Full Bilingual Support**: UI, system tray, and context menus fully support English and Simplified Chinese, automatically detecting Windows system locale with instantaneous switching.
- **Multiple Simultaneous Counters**: Spawn multiple floating widgets at once, each with independent labels, custom styles, hotkeys, countdown timers, and auto-counting rules.
- **Gamer-Friendly & Zero Misclicks**: Supports global hotkeys and mouse side buttons (Mouse4/Mouse5). Anti-repeat by default, with optional "Hold-to-Repeat" and customizable repeat rates. Toggle "Click-Through" so mouse clicks pass directly through to games and underlying software.
- **Local OBS Browser Source**: Built-in lightweight HTTP + Server-Sent Events (SSE) server. Paste widget URLs directly into OBS Studio for zero-latency capture, true transparent backgrounds, and smooth CSS animations.
- **Modern Aesthetics & AI-Powered Skins**:
  - Built-in palettes and designer presets. Real-time screen color picker, custom font sizes, and opacity adjustments.
  - Full Custom CSS support with **One-Click Copy AI Spec Guide**—let LLMs design bespoke skins for you.
- **Smart Auto Counting & Timers**: Trigger counts without touching hotkeys: rapid taps, long presses, key sequences (combos), periodic timers, countdowns, and cross-counter linking, optionally restricted to specific game/app processes. Custom Python rule scripts are supported with AI prompt guides.
- **Lightweight & Portable**: Single executable, auto-saves window positions and current values, docks in the system tray.

---

### 🚀 Quick Start

#### 1. Requirements & Run
- **OS**: Windows 10 / 11
- **Launch**: Download `counter.exe` (or `counter-windows-amd64.zip`) from [Releases](https://github.com/leafluoye/FloatingCounter/releases) and double-click to run. No installation required.
- On first launch, `counter_config.json` is automatically created in the same directory to persist your counters and preferences.

<details>
<summary><b>🛠️ Developers: Run from Source</b></summary>

```bash
# 1. Clone this repository
git clone https://github.com/leafluoye/FloatingCounter.git
cd FloatingCounter

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch application
python counter.py
```
</details>

#### 2. Basic Controls

**On the floating widget:**
- **Drag to Move**: Click and drag anywhere to relocate; remembers screen coordinates across multi-monitor setups.
- **Double-Click Value**: In-place inline edit to set any number directly (`Enter` to commit, `Esc` to cancel).
- **Right-Click**: Quick edit, reset to 0, toggle title, always-on-top, click-through, switch language, or open settings.

**On the system tray icon (bottom-right):**
- **Double-Click**: Open settings window.
- **Right-Click**: New counter, toggle global click-through, show/hide or reset individual counters, switch language, exit.

#### 3. Default Hotkeys

| Action | Default Hotkey | Description |
|---|---|---|
| **Count +1** | `Ctrl + Alt + ↑` | Non-repeating by default (Hold-to-Repeat optional) |
| **Count -1** | `Ctrl + Alt + ↓` | Non-repeating by default (Hold-to-Repeat optional) |
| **Reset to 0** | `Ctrl + Alt + 0` | Resets current counter to zero |
| **Toggle Click-Through** | `Ctrl + Alt + L` | Global hotkey to lock/unlock mouse click-through |

> 💡 All hotkeys can be rebound in **Settings → Basic & Hotkeys** by clicking **Record** (supports single keys, modifiers, numpad, and mouse side buttons; press `Esc` to cancel recording).

---

### 🎥 OBS Livestreaming Browser Source

1. Navigate to **Settings → Basic & Hotkeys** and check **Enable Local OBS Browser Source** (default port `18765`).
2. Click **Copy OBS URL** (e.g., `http://127.0.0.1:18765/counter/c_main`).
3. In OBS Studio, click `+` in the Sources dock → select **Browser**.
4. Paste the copied URL into the URL field and set your desired dimensions (e.g., Width 300, Height 120).
5. The OBS source natively renders transparent backgrounds and synchronizes animation states in real time.

---

### 🎨 Advanced Features

- **Hold-to-Repeat & Rate Tuning**  
  Enable "Hold to Repeat" under basic hotkeys. Adjust the initial trigger delay (e.g. 0.4s) and repeat interval with 0.01s granularity (e.g. 0.10s gives ~10 counts/sec).
- **Design Custom Skins with AI**  
  Open **Settings → Custom CSS**, click **📋 Copy AI Guide**, paste it into ChatGPT / Claude, and specify your theme (e.g., "cyberpunk neon glow", "pastel minimalist"). Paste the output CSS back into the editor for instant preview.
- **Automated Counting & Combo Triggers**  
  Open **Settings → Auto Counter** to add preset triggers like rapid tapping `F`, holding `E`, combo sequences like `Q, E, R`, or countdown timers. For conditional branching, use the **Custom Script** tab.

---

### ❓ FAQ

**Q: Windows SmartScreen blocked the app upon launch?**  
Unsigned open-source `.exe` binaries trigger this standard warning on Windows. Click **"More info" → "Run anyway"**. The entire codebase is open source and built transparently on GitHub Actions.

**Q: Why does the floating window disappear when my game starts?**  
Exclusive Fullscreen mode in Windows prevents desktop windows from rendering on top of the game. Switch your game display mode to **Borderless Windowed** mode.

**Q: Hotkeys do not respond inside certain games?**  
If a game runs with elevated Administrator privileges, standard-user background hooks cannot capture keystrokes. Restart as Administrator or right-click `counter.exe` and select **Run as administrator**.

**Q: How do I recover the widget if Click-Through is enabled?**  
Press the global click-through hotkey (default `Ctrl + Alt + L`) to unlock, or right-click the system tray icon to disable click-through.

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=leafluoye/FloatingCounter&type=Date)](https://star-history.com/#leafluoye/FloatingCounter&Date)

---

## 📄 License

Distributed under the **GNU General Public License v3.0 (GPL-3.0)**. See [`LICENSE`](./LICENSE) for details.


