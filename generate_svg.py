import random
import math

width = 800
height = 200

# SVG Header
svg_content = f"""<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Background Gradient -->
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050510" />
      <stop offset="50%" stop-color="#0b0c1b" />
      <stop offset="100%" stop-color="#02010a" />
    </linearGradient>

    <!-- Planet Gradient -->
    <linearGradient id="planet" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ff007a" />
      <stop offset="100%" stop-color="#7000ff" />
    </linearGradient>

    <!-- Moon Gradient -->
    <linearGradient id="moon" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00e5ff" />
      <stop offset="100%" stop-color="#0077ff" />
    </linearGradient>

    <!-- Star Glow Filter -->
    <filter id="glow">
      <feGaussianBlur stdDeviation="1.5" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <style>
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.2; transform: scale(0.8); }}
        50% {{ opacity: 1; transform: scale(1.2); }}
      }}
      @keyframes float {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-8px); }}
      }}
      @keyframes shoot {{
        0% {{ transform: translate(0, 0) rotate(45deg); opacity: 1; }}
        100% {{ transform: translate(-300px, 300px) rotate(45deg); opacity: 0; }}
      }}
      .star {{
        animation: twinkle infinite ease-in-out;
      }}
      .planet-group {{
        animation: float 6s infinite ease-in-out;
      }}
      .shooting-star {{
        animation: shoot infinite linear;
        opacity: 0;
      }}
    </style>
  </defs>

  <!-- Background -->
  <rect width="{width}" height="{height}" fill="url(#bg)" rx="15" />
"""

# Generate Stars
random.seed(42) # For consistent results
colors = ["#ffffff", "#a3b8cc", "#00e5ff", "#ff007a"]
for _ in range(150):
    x = random.uniform(0, width)
    y = random.uniform(0, height)
    r = random.uniform(0.5, 2.0)
    delay = random.uniform(0, 5)
    duration = random.uniform(2, 6)
    color = random.choice(colors)
    if random.random() > 0.8:
        # Glowing star
        svg_content += f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}" filter="url(#glow)" class="star" style="animation-duration: {duration:.1f}s; animation-delay: {delay:.1f}s; transform-origin: {x:.1f}px {y:.1f}px;" />\n'
    else:
        # Normal star
        svg_content += f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}" opacity="0.8" class="star" style="animation-duration: {duration:.1f}s; animation-delay: {delay:.1f}s; transform-origin: {x:.1f}px {y:.1f}px;" />\n'

# Add Shooting Stars
for _ in range(3):
    x = random.uniform(width * 0.5, width + 100)
    y = random.uniform(-100, height * 0.5)
    delay = random.uniform(1, 10)
    duration = random.uniform(1, 3)
    svg_content += f"""
  <g class="shooting-star" style="animation-duration: {duration:.1f}s; animation-delay: {delay:.1f}s;">
    <line x1="{x:.1f}" y1="{y:.1f}" x2="{x+60:.1f}" y2="{y-60:.1f}" stroke="url(#moon)" stroke-width="1.5" stroke-linecap="round" opacity="0.6"/>
    <circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="#ffffff" filter="url(#glow)" />
  </g>
"""

# Add Planets
svg_content += """
  <!-- Celestial Bodies -->
  <g class="planet-group" style="animation-duration: 8s;">
    <!-- Large Planet (Right) -->
    <circle cx="700" cy="100" r="60" fill="url(#planet)" opacity="0.9" />
    <!-- Planet Ring -->
    <ellipse cx="700" cy="100" rx="90" ry="20" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.4" transform="rotate(-15, 700, 100)" />
    <!-- Crater -->
    <circle cx="680" cy="80" r="12" fill="#000000" opacity="0.2" />
    <circle cx="720" cy="120" r="8" fill="#000000" opacity="0.2" />
    <circle cx="730" cy="70" r="15" fill="#000000" opacity="0.2" />
  </g>

  <g class="planet-group" style="animation-duration: 6s; animation-delay: -3s;">
    <!-- Small Moon (Left) -->
    <circle cx="100" cy="50" r="25" fill="url(#moon)" opacity="0.8" filter="url(#glow)"/>
  </g>
"""

# Text overlay
svg_content += """
  <!-- Welcome Text -->
  <g style="font-family: 'Courier New', Courier, monospace; font-weight: bold;">
    <text x="50%" y="45%" fill="#ffffff" font-size="28" text-anchor="middle" filter="url(#glow)">WELCOME TO MY UNIVERSE</text>
    <text x="50%" y="65%" fill="#00e5ff" font-size="14" text-anchor="middle" opacity="0.8" letter-spacing="2">DEVELOPER • CREATOR • EXPLORER</text>
  </g>
</svg>
"""

with open("assets/space-banner.svg", "w") as f:
    f.write(svg_content)
