# Particle Flow - Gesture Controlled 3D Particle System

Real-time gesture-controlled 3D particle system powered by Three.js and MediaPipe Hands. Particles morph into beautiful shapes based on your hand gestures captured via webcam.

## Technologies Used

| Category | Technology | Purpose |
|----------|-----------|---------|
| 3D Rendering | [Three.js](https://threejs.org/) | Core 3D scene, particle system, camera, and renderer |
| Shaders | Custom GLSL Vertex/Fragment Shaders | Per-particle size attenuation, alpha fade, additive blending |
| Post-processing | Three.js EffectComposer + UnrealBloomPass | Glow/bloom effects on particles |
| Gesture Recognition | [MediaPipe Hands](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker) | Real-time 21-point hand landmark detection via webcam |
| Physics | Custom CPU Spring-Damper System | Attractor forces, velocity damping, trail effects |
| UI | Vanilla HTML/CSS/JS | Glassmorphism control panel, range sliders, toggle switches |
| Build | None (single-file, zero-dependency) | Pure ES modules via import map, no bundler required |

## Features

### Hand Gesture Control

Detects four gestures via webcam with stability filtering:

| Gesture | Shape | Behavior |
|---------|-------|----------|
| Open Palm | Heart | Particles expand outward, then converge into a heart |
| Fist | Rose | Particles aggregate into a rose flower pattern |
| Point (Index) | Saturn | Particles form a Saturn-like ringed sphere |
| Peace Sign | Firework | Particles burst into a firework explosion pattern |

### Particle System

- **Configurable particle count** (100 ~ 10,000, default 4,000)
- **Custom particle texture** with soft glow generated via canvas
- **Additive blending** for luminous, overlapping particle effects
- **Per-particle velocity and acceleration** with spring-damper physics
- **Trail/flocking effect** via velocity damping slider
- **Frame-rate independent** physics using actual delta time

### Model Transitions

- **Smooth morphing** via smoothstep easing between current and target positions
- **Hold phase** — particles pause briefly at target shape for visual impact
- **Release phase** — ease-in quadratic blend back to free physics (no abrupt snap)
- **State machine** architecture: `idle -> morphing -> holding -> releasing -> idle`
- **Custom JSON import** — load your own 3D point cloud models

### Visual Effects

- **Unreal Bloom** post-processing with adjustable strength, radius, and threshold
- **Starfield background** — procedurally generated twinkling stars
- **Dynamic camera** — responds to mouse position with smooth lerp
- **Webcam overlay** with hand landmark visualization
- **HUD display** — real-time particle count, FPS, and gesture state

### Control Panel

- Particle count, size, and base color
- Physics parameters: speed, attraction, damping
- Bloom intensity, radius, and threshold
- Webcam and HUD visibility toggles
- Preset configurations (Cosmic, Neon, Fire, Ice)
- Model import (JSON point cloud format)

## Quick Start

No build step needed. Serve the file with any static HTTP server:

```bash
# Python
python -m http.server 8000

# Node.js
npx serve .

# VS Code
# Use "Live Server" extension
```

Then open `http://localhost:8000/showhand.html` in a modern browser (Chrome/Edge recommended for MediaPipe support).

## Browser Requirements

- **WebRTC** — required for webcam access
- **WebGL 2.0** — required for Three.js rendering
- **ES Modules** — required for import map support
- Recommended: Chrome 90+ or Edge 90+

## Project Structure

```
showhand.html          # Single-file application (HTML + CSS + JS + GLSL)
generate_canvas.py     # Helper script for generating canvas textures
luminous-threshold.md  # Bloom threshold reference notes
luminous-threshold.png # Bloom threshold reference image
```

## License

MIT
