"""
Luminous Threshold — Canvas Expression
A meticulously crafted composition embodying the philosophy of gathered light.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# Canvas dimensions (portrait, museum-quality)
W, H = 2400, 3200
BG = (5, 5, 16)  # Deep void black

# Color palette
CYAN = (0, 229, 255)
VIOLET = (124, 77, 255)
WARM_WHITE = (255, 248, 240)
COOL_WHITE = (200, 240, 255)
DIM_CYAN = (0, 120, 140)
DIM_VIOLET = (60, 40, 130)

# Font paths
FONT_DIR = r"C:\Users\TX\.claude\plugins\cache\anthropic-agent-skills\claude-api\690f15cac7f7\skills\canvas-design\canvas-fonts"

def load_font(name, size):
    try:
        return ImageFont.truetype(f"{FONT_DIR}\\{name}", size)
    except:
        return ImageFont.load_default()

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def draw_radial_dot(img, cx, cy, radius, color, alpha_peak=255):
    """Draw a single luminous dot with radial gradient falloff."""
    r, g, b = color
    bbox_x0 = max(0, int(cx - radius))
    bbox_y0 = max(0, int(cy - radius))
    bbox_x1 = min(img.width, int(cx + radius))
    bbox_y1 = min(img.height, int(cy + radius))

    for y in range(bbox_y0, bbox_y1):
        for x in range(bbox_x0, bbox_x1):
            dx = x - cx
            dy = y - cy
            dist = math.sqrt(dx*dx + dy*dy) / radius
            if dist > 1.0:
                continue

            # Multi-stop radial gradient: white core → color → transparent
            if dist < 0.15:
                # Bright white core
                t = dist / 0.15
                a = int(alpha_peak * (1.0 - t * 0.05))
                pr, pg, pb = 255, 255, 255
            elif dist < 0.35:
                # Transition to color
                t = (dist - 0.15) / 0.20
                a = int(alpha_peak * 0.95 * (1.0 - t * 0.3))
                pr = int(255 + (r - 255) * t)
                pg = int(255 + (g - 255) * t)
                pb = int(255 + (b - 255) * t)
            elif dist < 0.65:
                # Color at reduced intensity
                t = (dist - 0.35) / 0.30
                a = int(alpha_peak * 0.65 * (1.0 - t * 0.5))
                pr, pg, pb = r, g, b
            else:
                # Fade to transparent
                t = (dist - 0.65) / 0.35
                falloff = 1.0 - t
                falloff = falloff * falloff  # quadratic
                a = int(alpha_peak * 0.32 * falloff)
                pr = int(r * 0.5)
                pg = int(g * 0.5)
                pb = int(b * 0.5)

            if a < 1:
                continue

            # Get existing pixel and blend (additive)
            ox, oy, ob, _ = img.getpixel((x, y))
            # Additive blending capped at 255
            nr = min(255, ox + int(pr * a / 255))
            ng = min(255, oy + int(pg * a / 255))
            nb = min(255, ob + int(pb * a / 255))
            img.putpixel((x, y), (nr, ng, nb, 255))


def draw_soft_glow(img, cx, cy, radius, color, intensity=0.3):
    """Draw a large soft glow behind the particle cluster."""
    overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    r, g, b = color
    steps = 40
    for i in range(steps):
        t = i / steps
        curr_r = radius * (1.0 - t * 0.7)
        alpha = int(255 * intensity * (1.0 - t) ** 2)
        if alpha < 1:
            continue
        draw.ellipse(
            [cx - curr_r, cy - curr_r, cx + curr_r, cy + curr_r],
            fill=(r, g, b, alpha)
        )
    img.alpha_composite(overlay)


def draw_line(draw, x0, y0, x1, y1, color, width=1):
    """Draw a thin reference line."""
    draw.line([(x0, y0), (x1, y1)], fill=color, width=width)


def main():
    random.seed(42)  # Reproducible masterpiece

    img = Image.new('RGBA', (W, H), BG + (255,))
    draw = ImageDraw.Draw(img)

    # Fonts
    font_label = load_font("GeistMono-Regular.ttf", 18)
    font_label_sm = load_font("DMMono-Regular.ttf", 14)
    font_title = load_font("Italiana-Regular.ttf", 72)
    font_subtitle = load_font("Jura-Light.ttf", 28)
    font_marker = load_font("IBMPlexMono-Regular.ttf", 12)
    font_coord = load_font("JetBrainsMono-Regular.ttf", 11)

    # === LAYER 1: Background grid (extremely subtle) ===
    grid_color = (12, 14, 28, 255)
    grid_spacing = 80
    for gx in range(0, W, grid_spacing):
        draw.line([(gx, 0), (gx, H)], fill=grid_color, width=1)
    for gy in range(0, H, grid_spacing):
        draw.line([(0, gy), (W, gy)], fill=grid_color, width=1)

    # === LAYER 2: Soft ambient glows ===
    # Primary glow (cyan) — slightly left of center
    cx_main, cy_main = W * 0.42, H * 0.44
    draw_soft_glow(img, cx_main, cy_main, 600, CYAN, 0.08)
    # Secondary glow (violet) — overlapping, slightly offset
    draw_soft_glow(img, cx_main + 120, cy_main - 80, 450, VIOLET, 0.06)

    # === LAYER 3: Reference lines and systematic markers ===
    margin = 120

    # Horizontal reference lines
    ref_y_positions = [H * 0.18, H * 0.35, H * 0.52, H * 0.68, H * 0.82]
    for ry in ref_y_positions:
        draw_line(draw, margin, int(ry), W - margin, int(ry), (20, 24, 42, 255), 1)

    # Vertical reference lines
    ref_x_positions = [W * 0.22, W * 0.38, W * 0.55, W * 0.72]
    for rx in ref_x_positions:
        draw_line(draw, int(rx), margin, int(rx), H - margin, (20, 24, 42, 255), 1)

    # Cross-hair markers at intersections
    cross_size = 8
    for rx in ref_x_positions:
        for ry in ref_y_positions:
            ix, iy = int(rx), int(ry)
            draw_line(draw, ix - cross_size, iy, ix + cross_size, iy, (30, 35, 55, 255), 1)
            draw_line(draw, ix, iy - cross_size, ix, iy + cross_size, (30, 35, 55, 255), 1)

    # === LAYER 4: Coordinate labels along margins ===
    for i, rx in enumerate(ref_x_positions):
        label = f"x{i+1}: {rx:.0f}"
        draw.text((int(rx) + 6, margin - 22), label, fill=(50, 58, 80, 255), font=font_coord)

    for i, ry in enumerate(ref_y_positions):
        label = f"y{i+1}: {ry:.0f}"
        draw.text((margin + 6, int(ry) + 4), label, fill=(50, 58, 80, 255), font=font_coord)

    # === LAYER 5: Dense particle cluster (the heart of the piece) ===
    # Generate particle positions — a convergence field
    particles = []
    num_particles = 1800

    for _ in range(num_particles):
        # Radial distribution — denser at center, sparser at edges
        angle = random.uniform(0, 2 * math.pi)
        # Power distribution for natural clustering
        r_norm = random.random() ** 0.6
        spread = r_norm * 380

        px = cx_main + spread * math.cos(angle) + random.gauss(0, 15)
        py = cy_main + spread * math.sin(angle) + random.gauss(0, 15)

        # Vary size based on distance from center
        size = 2.5 + (1.0 - r_norm) * 8.0 + random.uniform(-1, 1)
        size = max(1.5, size)

        # Color: blend cyan/violet based on angle and distance
        color_t = (math.sin(angle * 2 + r_norm * 3) + 1) / 2
        if color_t < 0.5:
            color = CYAN
            alpha = int(200 + (1.0 - r_norm) * 55)
        else:
            color = VIOLET
            alpha = int(180 + (1.0 - r_norm) * 55)

        particles.append((px, py, size, color, alpha))

    # Add a ring of particles (Saturn-like orbit)
    ring_radius = 320
    ring_particles = 400
    for _ in range(ring_particles):
        angle = random.uniform(0, 2 * math.pi)
        r_jitter = ring_radius + random.gauss(0, 18)
        px = cx_main + r_jitter * math.cos(angle)
        py = cy_main + r_jitter * math.sin(angle) * 0.25 + random.gauss(0, 5)
        size = random.uniform(1.5, 3.5)
        color = DIM_CYAN if random.random() > 0.4 else DIM_VIOLET
        alpha = int(80 + random.random() * 80)
        particles.append((px, py, size, color, alpha))

    # Sort by size (smaller on top for depth)
    particles.sort(key=lambda p: -p[2])

    # Draw particles
    for px, py, size, color, alpha in particles:
        if 0 <= px < W and 0 <= py < H:
            draw_radial_dot(img, px, py, size, color, alpha)

    # === LAYER 6: Scattered outlier particles ===
    outlier_count = 200
    for _ in range(outlier_count):
        px = random.uniform(margin, W - margin)
        py = random.uniform(margin, H - margin)
        # Skip if too close to main cluster
        dist_to_center = math.sqrt((px - cx_main)**2 + (py - cy_main)**2)
        if dist_to_center < 450:
            continue
        size = random.uniform(1.0, 2.5)
        color = random.choice([CYAN, VIOLET, DIM_CYAN])
        alpha = int(30 + random.random() * 60)
        draw_radial_dot(img, px, py, size, color, alpha)

    # === LAYER 7: Typography — sparse, clinical, essential ===

    # Main title (upper left, very thin)
    title_text = "LUMINOUS THRESHOLD"
    draw.text((margin + 20, margin + 30), title_text, fill=(60, 70, 95, 255), font=font_title)

    # Subtitle
    subtitle_text = "A study in gathered luminance"
    draw.text((margin + 24, margin + 115), subtitle_text, fill=(45, 52, 72, 255), font=font_subtitle)

    # Section markers (systematic reference labels)
    markers = [
        (W - margin - 180, margin + 30, "FIG. 01", font_label),
        (W - margin - 180, margin + 55, "CONVERGENCE FIELD", font_label_sm),
        (W - margin - 180, margin + 80, "n = 1800", font_marker),
        (W - margin - 180, margin + 100, "r_max = 380", font_marker),
    ]
    for mx, my, text, fnt in markers:
        draw.text((mx, my), text, fill=(55, 63, 85, 255), font=fnt)

    # Bottom-left systematic label
    draw.text((margin + 20, H - margin - 80), "PLATE I", fill=(40, 48, 68, 255), font=font_label)
    draw.text((margin + 20, H - margin - 55), "Threshold observation · Series A", fill=(35, 42, 60, 255), font=font_label_sm)

    # Bottom-right coordinates
    coord_text = f"({int(cx_main)}, {int(cy_main)}) · {num_particles} elements"
    draw.text((W - margin - 320, H - margin - 55), coord_text, fill=(40, 48, 68, 255), font=font_coord)

    # Center-bottom notation
    notation = "AdditiveBlending · RadialGradient · 256px CanvasTexture"
    draw.text((W // 2 - 240, H - margin - 30), notation, fill=(30, 36, 52, 255), font=font_marker)

    # === LAYER 8: Scale bar (bottom area) ===
    bar_y = H - margin - 120
    bar_x0 = margin + 20
    bar_x1 = bar_x0 + 300
    draw_line(draw, bar_x0, bar_y, bar_x1, bar_y, (50, 58, 80, 255), 1)
    draw_line(draw, bar_x0, bar_y - 6, bar_x0, bar_y + 6, (50, 58, 80, 255), 1)
    draw_line(draw, bar_x1, bar_y - 6, bar_x1, bar_y + 6, (50, 58, 80, 255), 1)
    draw.text((bar_x0 + 120, bar_y + 10), "100 units", fill=(40, 48, 68, 255), font=font_marker)

    # === LAYER 9: Corner registration marks ===
    mark_len = 30
    mark_color = (35, 40, 60, 255)
    corners = [
        (margin, margin),
        (W - margin, margin),
        (margin, H - margin),
        (W - margin, H - margin),
    ]
    for cx, cy in corners:
        dx = mark_len if cx < W // 2 else -mark_len
        dy = mark_len if cy < H // 2 else -mark_len
        draw_line(draw, cx, cy, cx + dx, cy, mark_color, 1)
        draw_line(draw, cx, cy, cx, cy + dy, mark_color, 1)

    # === FINAL: Convert to RGB and save ===
    final = Image.new('RGB', (W, H), BG)
    final.paste(img, (0, 0), img)
    final.save(r"d:\website-showhand\luminous-threshold.png", "PNG", quality=95)
    print("Canvas saved: luminous-threshold.png")
    print(f"Dimensions: {W}x{H}")
    print(f"Particles rendered: {num_particles + ring_particles + outlier_count}")


if __name__ == "__main__":
    main()
