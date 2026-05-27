# Particle Flow - Gesture Controlled 3D Particle System

A real-time gesture-controlled 3D particle system. Control thousands of particles with your bare hands via webcam — morph them into hearts, roses, Saturn rings, and fireworks using natural hand gestures.

![Three.js](https://img.shields.io/badge/Three.js-0.160.0-black?logo=threedotjs)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.4-blue?logo=google)
![WebGL](https://img.shields.io/badge/WebGL-2.0-orange?logo=webgl)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Table of Contents

- [Demo](#demo)
- [Technologies](#technologies)
- [Features](#features)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Architecture](#architecture)
- [Gesture Reference](#gesture-reference)
- [Control Panel Reference](#control-panel-reference)
- [Custom Model Import](#custom-model-import)
- [Browser Requirements](#browser-requirements)
- [Known Limitations](#known-limitations)
- [License](#license)

---

## Demo

1. Open the app in Chrome/Edge
2. Sign in with demo credentials (`admin` / `admin123`)
3. Click **Initialize System** to start the webcam
4. Show your hand to the camera and change gestures to morph particles

---

## Technologies

### Core Stack

| Category | Technology | Version | Purpose |
|----------|-----------|---------|---------|
| 3D Rendering | [Three.js](https://threejs.org/) | 0.160.0 | Scene graph, particle system, camera, renderer |
| Shaders | Custom GLSL | — | Per-particle size attenuation, alpha fade, dual-color blending, glow |
| Post-processing | Three.js EffectComposer + UnrealBloomPass | 0.160.0 | Configurable bloom/glow effects |
| Gesture Recognition | [MediaPipe Hands](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker) | 0.4.1675469240 | Real-time 21-point hand landmark detection via webcam |
| Camera Utils | @mediapipe/camera_utils | latest | Webcam stream management for MediaPipe |
| Physics | Custom CPU spring-damper system | — | Attractor forces, swirl, velocity damping, trail effects |
| UI | Vanilla HTML/CSS/JS | — | Glassmorphism panels, custom sliders, toggle switches |
| Login System | Client-side session (localStorage/sessionStorage) | — | Login gate with session persistence |
| Build System | None | — | Pure ES modules via import map, zero bundler |

### Rendering Pipeline

```
Webcam Frame
    │
    ▼
MediaPipe Hands ──► 21 Landmarks ──► Gesture Classification
    │                                      │
    │                                      ▼
    │                              Physics Profiles
    │                              (attract, stiff, speed, trail, swirl)
    │                                      │
    ▼                                      ▼
Hand Canvas Overlay              CPU Spring-Damper Simulation
                                         │
                                         ▼
                                 THREE.Points + Custom ShaderMaterial
                                         │
                                         ▼
                                 EffectComposer ──► UnrealBloomPass
                                         │
                                         ▼
                                      Screen
```

---

## Features

### Hand Gesture Control

Detects gestures via webcam with stability filtering (ring buffer of 8 frames, 60% majority threshold + 4 consecutive frames required):

| Gesture | Fingers | Shape | Particle Behavior |
|---------|---------|-------|-------------------|
| Open Palm | 5 | Heart | Particles expand outward, converge into a parametric heart |
| Fist | 0 | Rose | Particles aggregate into a Fibonacci-spiral rose flower |
| Point (Index) | 1 | Saturn | Particles form a ringed sphere (planet + tilted ring) |
| Peace Sign | 2 | Firework | Particles burst into multi-center firework explosions |

Each gesture maps to a distinct physics profile controlling attraction, stiffness, speed, trail, and swirl.

### Particle System

- **500 to 20,000 particles** (default 8,000) with real-time count adjustment
- **Custom GLSL shaders** — vertex: size attenuation + pulsing; fragment: dual-color blend + glow + alpha falloff
- **Dynamic particle texture** — 256x256 canvas with 10-stop radial gradient, rebuilt on color change
- **Additive blending** for luminous overlapping effects
- **Spring-damper physics** — position-dependent stiffness, swirl via cross-product, boundary wrapping
- **Frame-rate independent** simulation using actual delta time

### 3D Shape Generators

| Shape | Algorithm | Details |
|-------|-----------|---------|
| Heart | Parametric equation | `x=16sin^3(t)`, `y=13cos(t)-5cos(2t)-2cos(3t)-cos(4t)`, surface scatter |
| Rose | Fibonacci spiral | 6 layered petals, golden angle distribution, dense center + stamens |
| Saturn | Sphere + ring | 40% planet sphere + 60% tilted ring (radius 120-200) |
| Firework | Multi-burst | 5 random burst centers with power-distributed radius |

### Model Transition System

State machine: `idle → morphing → holding → releasing → idle`

- **Morphing** — smoothstep easing (`t*t*(3-2t)`) from current to target positions
- **Holding** — velocities zeroed, particles pause at shape for visual impact
- **Releasing** — ease-in quadratic blend back to free physics
- Configurable transition speed (1-4s) and hold duration (0.5-6s)

### Visual Effects

- **Unreal Bloom** — adjustable strength (0-5), radius (0-1), threshold (0-1)
- **Starfield** — 4,000 twinkling stars on a spherical shell (radius 700-1000)
- **Dynamic camera** — smooth lerp toward mouse position
- **Exponential fog** — depth atmosphere at `0.0005` density
- **ACES Filmic tone mapping** with `SRGBColorSpace`
- **4 color presets**: Nebula, Fire Storm, Ice Crystal, Matrix

### Login System

- Dark-themed glassmorphism login page with animated particle background
- Session persistence via `localStorage` (remember me) or `sessionStorage`
- Session guard on main page — redirects unauthorized users
- Logout button in the control panel area
- Demo accounts: `admin` / `admin123`, `user` / `user123`

### Control Panel

Glassmorphism panel with real-time controls for:

- Particle count, size, speed, primary/secondary colors
- Bloom strength, radius, threshold, on/off
- Attraction force, spring stiffness, damping, trail length
- Swirl and repulsion mode toggles
- 4 preset models + JSON point cloud import
- Auto-rotation toggle, fullscreen (F11)

### HUD & Diagnostics

- **Gesture HUD** — camera status, hand detection, current gesture, opening degree meter
- **Stats display** — FPS, particle count, gesture state with color-coded indicator
- **Webcam overlay** — mirrored video with hand landmark canvas

---

## Quick Start

No build step needed. Serve with any static HTTP server:

```bash
# Python
python -m http.server 8000

# Node.js
npx serve .

# VS Code Live Server extension
```

Then open `http://localhost:8000/login.html` in Chrome or Edge.

**Demo login:** `admin` / `admin123`

---

## Project Structure

```
particle-flow/
├── showhand.html              # Main application (3D scene + gesture control + UI)
├── login.html                 # Login page with session management
├── generate_canvas.py         # Helper script (Python + Pillow) for reference artwork
├── luminous-threshold.md      # Design philosophy document
├── luminous-threshold.png     # Generated reference artwork
└── README.md                  # This file
```

Both HTML files are self-contained single-file applications (HTML + CSS + JS + GLSL inline). No bundler, no `node_modules`, no build step.

---

## Architecture

### showhand.html

```
┌─────────────────────────────────────────────┐
│  <style>  (~600 lines)                       │
│  Glassmorphism UI, responsive layout         │
├─────────────────────────────────────────────┤
│  <body>                                      │
│    #intro-overlay     Start screen           │
│    #control-panel     Parameter controls      │
│    #gesture-hud       Status badges           │
│    #stats-display     FPS + gesture state     │
│    #webcam-container  Camera + hand overlay   │
├─────────────────────────────────────────────┤
│  <script type="module">                      │
│    Session Guard                             │
│    Three.js Scene Setup                      │
│    Starfield (custom shader, 4000 stars)     │
│    Particle System (custom shader, N pts)    │
│    Physics Engine (spring-damper CPU)        │
│    Shape Generators (heart/rose/saturn/fw)   │
│    Model Transition State Machine            │
│    MediaPipe Hands Integration               │
│    Gesture Classification + Stability        │
│    UI Event Handlers                         │
│    Animation Loop                            │
└─────────────────────────────────────────────┘
```

### login.html

```
┌─────────────────────────────────────────────┐
│  <style>  (glassmorphism + animations)       │
├─────────────────────────────────────────────┤
│  <canvas>  Background particle network       │
│  Login Card                                  │
│    Username / Password fields                │
│    Remember me / Forgot password             │
│    Submit with loading spinner               │
├─────────────────────────────────────────────┤
│  <script>                                    │
│    Canvas particle animation                 │
│    Password visibility toggle                │
│    Auth logic (demo accounts)                │
│    Session storage                           │
│    Redirect to showhand.html                 │
└─────────────────────────────────────────────┘
```

---

## Gesture Reference

### Finger Detection

- **Thumb**: tip-to-index-MCP distance > 0.06 threshold
- **Other fingers**: tip Y position vs PIP joint Y (MediaPipe Y-down)

### Opening Degree

Thumb tip (landmark 4) to index tip (landmark 8) distance, normalized to 0-1 using calibrated min/max, mapped with smoothstep easing to a disperse factor.

### Physics Profiles per Gesture

| Gesture | Repulse | Attract | Stiff | Speed | Size | Trail | Swirl |
|---------|---------|---------|-------|-------|------|-------|-------|
| Fist | Off | 3.0 | 2.5 | 0.5 | 0.4 | 0.90 | Off |
| Point | Off | 2.0 | 1.5 | 0.8 | 0.7 | 0.93 | Off |
| Peace | Off | 1.2 | 1.0 | 1.0 | 1.0 | 0.95 | On |
| Open | On | 0.5 | 0.3 | 1.5 | 1.8 | 0.97 | Off |

All parameters are smoothly interpolated each frame (factor ~ dt * 6).

---

## Control Panel Reference

### Particle System

| Control | Range | Default |
|---------|-------|---------|
| Count | 500 - 20,000 | 8,000 |
| Size | 0.5 - 8.0 | 2.0 |
| Speed | 0.1 - 5.0 | 1.0 |
| Primary Color | color picker | #00e5ff |
| Secondary Color | color picker | #7c4dff |

### Post Processing

| Control | Range | Default |
|---------|-------|---------|
| Bloom Strength | 0 - 5.0 | 1.5 |
| Bloom Radius | 0 - 1.0 | 0.4 |
| Bloom Threshold | 0 - 1.0 | 0.1 |

### Interaction Physics

| Control | Range | Default |
|---------|-------|---------|
| Attraction Force | 5 - 200 | 50 |
| Spring Stiffness | 0.01 - 0.30 | 0.08 |
| Damping Ratio | 0.1 - 2.0 | 0.85 |
| Trail Length | 0.80 - 0.99 | 0.94 |

### Color Presets

| Preset | Colors | Bloom | Speed | Trail |
|--------|--------|-------|-------|-------|
| Nebula | #7c4dff / #448aff | 2.0 | 0.8 | 0.96 |
| Fire Storm | #ff6b35 / #ff1744 | 2.5 | 2.0 | 0.90 |
| Ice Crystal | #00e5ff / #80d8ff | 1.2 | 0.5 | 0.97 |
| Matrix | #22c55e / #76ff03 | 1.8 | 1.5 | 0.92 |

---

## Custom Model Import

Import your own 3D point clouds via the **Import JSON Point Cloud** button. Supported formats:

```json
// Format 1: Array of [x,y,z]
[[10, 20, 30], [40, 50, 60], ...]

// Format 2: Flat array
[10, 20, 30, 40, 50, 60, ...]

// Format 3: Object with points key
{ "points": [[10, 20, 30], ...] }

// Format 4: Separate axis arrays
{ "x": [10, 40, ...], "y": [20, 50, ...], "z": [30, 60, ...] }
```

All coordinates are scaled by 100x on import.

---

## Browser Requirements

| Feature | Required For |
|---------|-------------|
| WebRTC / getUserMedia | Webcam access for hand tracking |
| WebGL 2.0 | Three.js rendering |
| ES Modules + Import Map | Script loading |
| Backdrop Filter | Glassmorphism UI panels |

**Recommended:** Chrome 90+ or Edge 90+ (best MediaPipe WASM performance)

---

## Known Limitations

- **Single-hand only** — MediaPipe configured for `maxNumHands: 1`
- **Client-side auth** — login is a UI gate, not cryptographically secure; replace `DEMO_ACCOUNTS` with a real backend for production
- **No mobile optimization** — designed for desktop webcam; mobile front cameras may have performance issues
- **MediaPipe model loading** — first load requires downloading ~10MB of WASM/model files from CDN
- **Frame throttling** — MediaPipe skips every other frame for performance (`mpFrameSkip % 2`)

---

## License

MIT
