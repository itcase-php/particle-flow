# Particle Flow - Gesture Controlled 3D Particle System

A real-time gesture-controlled 3D particle system. Control thousands of particles with your bare hands via webcam — morph them into hearts, roses, Saturn rings, and fireworks using natural hand gestures.

![Three.js](https://img.shields.io/badge/Three.js-0.160.0-black?logo=threedotjs)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.4-blue?logo=google)
![WebGL](https://img.shields.io/badge/WebGL-2.0-orange?logo=webgl)
![JavaScript](https://img.shields.io/badge/ES2022-Modules-yellow?logo=javascript)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Table of Contents

- [Demo](#demo)
- [Technologies](#technologies)
- [Features](#features)
- [How It Works](#how-it-works)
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
2. Sign in with demo credentials (`admin` / `admin123`) or create a new account
3. Click **Initialize System** to start the webcam
4. Show your hand to the camera and change gestures to morph particles

**Demo login:** `admin` / `admin123` or `user` / `user123`

**Registration:** Click "Create Account" tab to register with a custom username, email, and password (min 8 characters).

---

## Technologies

### Core Stack

| Category | Technology | Version | CDN / Source | Purpose |
|----------|-----------|---------|-------------|---------|
| 3D Rendering | [Three.js](https://threejs.org/) | 0.160.0 | `unpkg.com/three@0.160.0` | Scene graph, BufferGeometry, Points, PerspectiveCamera, WebGLRenderer |
| Custom Shaders | GLSL ES 3.0 | — | Inline in showhand.html | Vertex: size attenuation + pulsing; Fragment: dual-color blend + glow + alpha falloff |
| Post-processing | Three.js EffectComposer + UnrealBloomPass | 0.160.0 | `unpkg.com/three@0.160.0/examples/jsm/` | Configurable bloom/glow with half-resolution for performance |
| Gesture Recognition | [MediaPipe Hands](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker) | 0.4.1675469240 | `cdn.jsdelivr.net/npm/@mediapipe/hands` | Real-time 21-point hand landmark detection via webcam (WASM) |
| Camera Utils | @mediapipe/camera_utils | latest | `cdn.jsdelivr.net/npm/@mediapipe/camera_utils` | Webcam stream management, frame loop for MediaPipe |
| Physics Engine | Custom CPU spring-damper | — | Inline in showhand.html | Attractor forces, swirl (cross-product), velocity damping, boundary wrapping, trail effects |
| Auth / Session | localStorage + sessionStorage | — | Browser native | Login/registration gate with SHA-256 hashed passwords, session persistence |
| UI Framework | Vanilla HTML/CSS/JS | — | No dependencies | Glassmorphism panels, custom sliders, toggle switches, responsive layout |
| Module System | ES Modules + Import Map | ES2022 | Browser native | Zero bundler, zero build step — pure browser-native module loading |

### CDN Import Map

```json
{
  "imports": {
    "three": "https://unpkg.com/three@0.160.0/build/three.module.js",
    "three/addons/": "https://unpkg.com/three@0.160.0/examples/jsm/"
  }
}
```

All dependencies are loaded from CDN at runtime. No `npm install`, no `node_modules`, no build step.

---

## Features

### Hand Gesture Control

Detects gestures via webcam with **adaptive calibration**, **landmark visibility filtering**, and **recency-weighted stability filtering** to prevent jitter:

| Gesture | Fingers | Shape | Particle Behavior |
|---------|---------|-------|-------------------|
| Open Palm | 5 | Heart | Particles expand outward, converge into a parametric heart |
| Fist | 0 | Rose | Particles aggregate into a Fibonacci-spiral rose flower |
| Point (Index) | 1 | Saturn | Particles form a ringed sphere (planet + tilted ring) |
| Peace Sign | 2 | Firework | Particles burst into multi-center firework explosions |

Each gesture maps to a distinct physics profile controlling attraction, stiffness, speed, trail, and swirl. Parameters are smoothly interpolated each frame (factor ~ `dt * 6`).

**Gesture detection enhancements:**
- **Visibility filtering** — MediaPipe landmark confidence scores (0-1) are checked against a 0.5 threshold; low-confidence joints are skipped to prevent false positives from occlusion
- **Adaptive calibration** — Hand size (wrist-to-middle-MCP) is tracked with exponential smoothing; pinch distance thresholds scale proportionally so small and large hands are both detected accurately
- **Recency-weighted stabilization** — Ring buffer of 8 frames uses linear weighting (recent frames score higher), requiring 60% weighted majority + 4 consecutive frames before switching gestures

### Particle System

- **500 to 20,000 particles** (default 8,000) with real-time count adjustment via slider
- **Custom GLSL shaders** with per-particle attributes:
  - **Vertex shader**: size attenuation (`300.0 / -mv.z`), pulsing animation via `sin(uTime)`
  - **Fragment shader**: dual-color blend via `mix()`, additive glow, alpha falloff with `smoothstep`
- **Dynamic particle texture** — 256x256 canvas with 10-stop radial gradient (white core -> bright -> color -> dim -> transparent), rebuilt on color change
- **Additive blending** (`THREE.AdditiveBlending`) for luminous overlapping effects
- **Spring-damper physics** — position-dependent stiffness, swirl via `Vec3.cross()`, boundary wrapping at 400-unit radius
- **Frame-rate independent** simulation using actual `deltaTime` from `THREE.Clock`
- **Half-resolution post-processing** for bloom (EffectComposer renders at 50% width/height)

### 3D Shape Generators

| Shape | Algorithm | Details |
|-------|-----------|---------|
| Heart | Parametric equation | `x=16sin^3(t)`, `y=13cos(t)-5cos(2t)-2cos(3t)-cos(4t)`, surface scatter with random radius |
| Rose | Fibonacci spiral | 6 layered petals, golden angle distribution (`137.508deg`), dense center + stamens |
| Saturn | Sphere + tilted ring | 40% planet sphere + 60% ring (radius 120-200, tilted 20deg) |
| Firework | Multi-burst | 5 random burst centers with power-distributed radius for explosive spread |

### Model Transition System

State machine: `idle -> morphing -> holding -> releasing -> idle`

- **Morphing** — smoothstep easing (`t*t*(3-2t)`) interpolating from current positions to target shape
- **Holding** — velocities zeroed, particles pause at shape for visual impact (configurable 0.5-6s)
- **Releasing** — ease-in quadratic blend (`t*t`) back to free physics simulation
- Configurable transition speed (1-4s) and hold duration via control panel

### Visual Effects

- **Unreal Bloom** (UnrealBloomPass) — adjustable strength (0-5), radius (0-1), threshold (0-1)
- **Starfield** — 4,000 twinkling stars on a spherical shell (radius 700-1000) with custom vertex shader for oscillating brightness
- **Dynamic camera** — smooth lerp toward mouse position for parallax effect
- **Exponential fog** — depth atmosphere at `0.0005` density
- **ACES Filmic tone mapping** with `SRGBColorSpace` for cinematic color grading
- **Grid helper** — subtle ground reference plane at y=-150
- **4 color presets**: Nebula, Fire Storm, Ice Crystal, Matrix

### Login & Registration System

- Dark-themed glassmorphism login page with animated canvas particle background (80 particles + connection lines)
- **Tab-based mode switching** between Sign In and Create Account with sliding indicator animation
- **GitHub-style registration** with real-time inline validation:
  - **Username**: 1-39 characters, alphanumeric + hyphens, no consecutive hyphens, availability check against demo + registered accounts
  - **Email**: format validation + uniqueness check
  - **Password**: minimum 8 characters with 4-level strength indicator (Weak/Fair/Good/Strong)
  - **Confirm password**: match verification
- **User database**: registered accounts stored in `localStorage` (`pf_users` key) with SHA-256 hashed passwords (SubtleCrypto with djb2 fallback for `file://` context)
- **Auto-login after registration** — redirects directly to the 3D experience
- **Session persistence**: `localStorage` (remember me) or `sessionStorage` (session-only) under `pf_session` key
- **Session guard with credential re-verification** on main page — on each page load, verifies the user still exists in the database and the stored password hash matches the session credential; halts module execution and redirects unauthorized users
- **Logout button** in the control panel area (visible when panel is collapsed)

### Control Panel

Glassmorphism panel with real-time controls for:

- **Particle System**: count, size, speed, primary/secondary colors (color picker + hex display)
- **Post Processing**: bloom strength, radius, threshold, on/off toggle
- **Physics**: attraction force, spring stiffness, damping ratio, trail length
- **Toggles**: swirl mode, repulsion mode
- **Presets**: 4 color presets (Nebula, Fire Storm, Ice Crystal, Matrix)
- **Models**: 4 shape presets (Heart, Rose, Saturn, Firework) via gesture or click
- **Import**: JSON point cloud import (4 supported formats)
- **Fullscreen**: F11 or button toggle
- **Auto-rotation**: scene rotation toggle

### HUD & Diagnostics

- **Gesture HUD** — camera status indicator (green/red dot), hand detection status, current gesture name with finger count, opening degree meter (0-100%)
- **Stats display** — live FPS counter, particle count, gesture state with color-coded indicator dot
- **Webcam overlay** — mirrored video feed with hand landmark canvas overlay (21 points + connections)

---

## How It Works

### Rendering Pipeline

```
Webcam Frame (640x480)
    |
    v
MediaPipe Hands (WASM) --> 21 Landmarks --> Gesture Classification
    |                                            |
    |                                            v
    |                                    Physics Profiles
    |                                    (attract, stiff, speed, trail, swirl)
    |                                            |
    v                                            v
Hand Canvas Overlay                  CPU Spring-Damper Simulation
                                           |
                                           v
                                   THREE.Points + Custom ShaderMaterial
                                   (BufferGeometry + Float32Array)
                                           |
                                           v
                                   EffectComposer --> UnrealBloomPass
                                   (half resolution for performance)
                                           |
                                           v
                                        Screen
```

### Gesture Detection Flow

1. **MediaPipe Hands** processes each webcam frame (throttled: every other frame) and returns 21 hand landmarks with per-landmark visibility scores
2. **Visibility filtering**: Landmarks below 0.5 confidence threshold are skipped, preventing false detections from occluded or uncertain joints
3. **Finger counting**: Thumb uses tip-to-index-MCP distance (>0.06 threshold); other fingers compare tip Y vs PIP joint Y — both require valid visibility
4. **Adaptive calibration**: Hand size (wrist-to-middle-MCP distance) is tracked with exponential smoothing (0.95/0.05); pinch thresholds scale proportionally so both small and large hands are detected accurately
5. **Opening degree**: Thumb tip to index tip distance, normalized to 0-1 using adaptive min/max, mapped with smoothstep easing
6. **Recency-weighted stability filter**: Ring buffer of 8 frames with linear weighting (recent frames count more); 60% weighted threshold + 4 consecutive frames required before gesture change
7. **Physics profile mapping**: Each gesture maps to a profile dictating particle behavior
8. **Smooth interpolation**: All physics parameters lerp toward target values each frame

### Particle Physics

Each frame, every particle undergoes:

1. **Attractor force**: Spring force toward hand position (F = stiffness * distance)
2. **Swirl**: Cross-product rotation around attractor axis
3. **Repulsion**: Inverse-square repulsion from center (when enabled)
4. **Damping**: Velocity multiplied by damping factor each frame
5. **Trail**: Previous position blending for motion blur effect
6. **Boundary wrap**: Particles beyond 400-unit radius are reflected through origin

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

**Demo login:** `admin` / `admin123` (or register a new account via the "Create Account" tab)

---

## Project Structure

```
particle-flow/
├── showhand.html              # Main application (3D scene + gesture control + UI)
├── login.html                 # Login/registration page with session management
├── generate_canvas.py         # Helper script (Python + Pillow) for reference artwork
├── luminous-threshold.md      # Design philosophy document
├── luminous-threshold.png     # Generated reference artwork
├── .gitignore                 # Git ignore rules
└── README.md                  # This file
```

Both HTML files are **self-contained single-file applications** (HTML + CSS + JS + GLSL inline). No bundler, no `node_modules`, no build step.

---

## Architecture

### showhand.html (~2500 lines)

```
+---------------------------------------------+
|  <style>  (~600 lines)                       |
|  Glassmorphism UI, responsive layout         |
+---------------------------------------------+
|  <body>                                      |
|    #intro-overlay     Start screen           |
|    #control-panel     Parameter controls      |
|    #gesture-hud       Status badges           |
|    #stats-display     FPS + gesture state     |
|    #webcam-container  Camera + hand overlay   |
+---------------------------------------------+
|  <script type="module">                      |
|    Session Guard + Credential Re-verification|
|    Three.js Scene Setup (renderer, camera)    |
|    Starfield (custom shader, 4000 stars)     |
|    Particle System (custom shader, N pts)    |
|    Physics Engine (spring-damper CPU)        |
|    Shape Generators (heart/rose/saturn/fw)   |
|    Model Transition State Machine            |
|    MediaPipe Hands Integration               |
|    Gesture Classification + Stability Filter |
|    UI Event Handlers (panel, sliders, btns)  |
|    Animation Loop (requestAnimationFrame)    |
+---------------------------------------------+
```

### login.html (~800 lines)

```
+---------------------------------------------+
|  <style>  (glassmorphism + animations)       |
+---------------------------------------------+
|  <canvas>  Background particle network       |
|  Login Card                                  |
|    Auth Tabs (Sign In / Create Account)      |
|    Username field + real-time validation     |
|    Email field (registration only)           |
|    Password field + strength indicator       |
|    Confirm password (registration only)      |
|    Remember me / Forgot password             |
|    Submit with loading spinner               |
+---------------------------------------------+
|  <script>                                    |
|    Canvas particle animation (80 particles)  |
|    Password visibility toggle                |
|    Mode management (signin/signup toggle)    |
|    GitHub-style validation functions         |
|    User database (localStorage + SHA-256)    |
|    Auth logic (demo + registered accounts)   |
|    Session storage (localStorage/session)    |
|    Redirect to showhand.html                 |
+---------------------------------------------+
```

---

## Gesture Reference

### Finger Detection

- **Visibility gate**: Each landmark is checked against a 0.5 confidence threshold before use — low-visibility joints are skipped entirely
- **Thumb**: tip-to-index-MCP distance > 0.06 threshold (only if both landmarks pass visibility check)
- **Other fingers**: tip Y position vs PIP joint Y (MediaPipe Y-down coordinate system), only evaluated when both landmarks are visible

### Adaptive Calibration

Hand size (wrist to middle MCP distance) is tracked with exponential moving average (factor 0.95). Pinch distance thresholds scale proportionally to observed hand size, ensuring accurate detection across different hand sizes.

### Opening Degree

Thumb tip (landmark 4) to index tip (landmark 8) distance, normalized to 0-1 using adaptive min/max (scaled to hand size), mapped with smoothstep easing to a disperse factor controlling particle spread.

### Physics Profiles per Gesture

| Gesture | Repulse | Attract | Stiff | Speed | Size | Trail | Swirl |
|---------|---------|---------|-------|-------|------|-------|-------|
| Fist | Off | 3.0 | 2.5 | 0.5 | 0.4 | 0.90 | Off |
| Point | Off | 2.0 | 1.5 | 0.8 | 0.7 | 0.93 | Off |
| Peace | Off | 1.2 | 1.0 | 1.0 | 1.0 | 0.95 | On |
| Open | On | 0.5 | 0.3 | 1.5 | 1.8 | 0.97 | Off |

All parameters are smoothly interpolated each frame (factor ~ dt * 6) to prevent jarring transitions.

---

## Control Panel Reference

### Particle System

| Control | Range | Default | Step |
|---------|-------|---------|------|
| Count | 500 - 20,000 | 8,000 | 500 |
| Size | 0.5 - 8.0 | 2.0 | 0.1 |
| Speed | 0.1 - 5.0 | 1.0 | 0.1 |
| Primary Color | color picker | #00e5ff | — |
| Secondary Color | color picker | #7c4dff | — |

### Post Processing

| Control | Range | Default | Step |
|---------|-------|---------|------|
| Bloom Strength | 0 - 5.0 | 1.5 | 0.1 |
| Bloom Radius | 0 - 1.0 | 0.4 | 0.05 |
| Bloom Threshold | 0 - 1.0 | 0.1 | 0.05 |

### Interaction Physics

| Control | Range | Default | Step |
|---------|-------|---------|------|
| Attraction Force | 5 - 200 | 50 | 5 |
| Spring Stiffness | 0.01 - 0.30 | 0.08 | 0.01 |
| Damping Ratio | 0.1 - 2.0 | 0.85 | 0.05 |
| Trail Length | 0.80 - 0.99 | 0.94 | 0.01 |

### Color Presets

| Preset | Primary | Secondary | Bloom | Speed | Trail |
|--------|---------|-----------|-------|-------|-------|
| Nebula | #7c4dff | #448aff | 2.0 | 0.8 | 0.96 |
| Fire Storm | #ff6b35 | #ff1744 | 2.5 | 2.0 | 0.90 |
| Ice Crystal | #00e5ff | #80d8ff | 1.2 | 0.5 | 0.97 |
| Matrix | #22c55e | #76ff03 | 1.8 | 1.5 | 0.92 |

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

All coordinates are scaled by 100x on import. The particle system will morph from the current shape to your imported point cloud using the same smooth transition system.

---

## Browser Requirements

| Feature | Required For | Minimum Version |
|---------|-------------|-----------------|
| WebRTC / getUserMedia | Webcam access for hand tracking | Chrome 53+, Edge 79+ |
| WebGL 2.0 | Three.js rendering | Chrome 56+, Edge 79+ |
| ES Modules + Import Map | Script loading (no bundler) | Chrome 89+, Edge 89+ |
| Backdrop Filter | Glassmorphism UI panels | Chrome 76+, Edge 79+ |
| SubtleCrypto (SHA-256) | Password hashing in registration | Chrome 37+, Edge 12+ (HTTPS/localhost only) |
| WebAssembly | MediaPipe Hands WASM runtime | Chrome 57+, Edge 16+ |

**Recommended:** Chrome 90+ or Edge 90+ (best MediaPipe WASM performance)

> **Note:** SubtleCrypto is only available in secure contexts (HTTPS or localhost). When opening via `file://` protocol, a non-cryptographic fallback hash is used for demo purposes.

---

## Known Limitations

- **Single-hand only** — MediaPipe configured for `maxNumHands: 1`
- **Client-side auth** — user registration and login are localStorage-based with SHA-256 hashed passwords; suitable for demos only, replace with a real backend for production
- **No mobile optimization** — designed for desktop webcam; mobile front cameras may have performance issues
- **MediaPipe model loading** — first load requires downloading ~10MB of WASM/model files from CDN
- **Frame throttling** — MediaPipe skips every other frame for performance (`mpFrameSkip % 2`)
- **No WebGL context loss handling** — browser GPU resets will freeze the application

---

## License

MIT
