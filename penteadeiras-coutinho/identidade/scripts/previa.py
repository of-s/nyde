"""Prévia de link 1200x630 (WhatsApp/Instagram) + trecho de <head> para o site."""
import json
from brand import *
R = os.path.abspath(f"{H}/../..")
w, h = 1200, 630
lw = 560; s = lw / LW; lh = LH * s
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{CREME}"/>'
       f'<rect x="28" y="28" width="{w-56}" height="{h-56}" fill="none" stroke="{BEGE}" stroke-width="2"/>'
       f'{logo_g("metal", CHOC, CARA, lw, (w-lw)/2, (h-lh)/2)}</svg>')
open(f"{R}/site/previa-link.svg", "w").write(svg)
json.dump([{"file": f"{R}/site/previa-link.png", "w": w, "h": h, "transparent": False, "html": svg}], open(f"{H}/jobs_previa.json", "w"))
open(f"{R}/site/head.html", "w").write('''<!-- Colar dentro do <head> do site (nunca depois do <body>). Trocar SEU-SITE pelo endereço real, igual ao publicado. -->
<meta property="og:title" content="Penteadeiras Coutinho">
<meta property="og:description" content="Penteadeiras com elegância para o seu momento diante do espelho.">
<meta property="og:image" content="https://SEU-SITE/previa-link.jpg?v=1">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="https://SEU-SITE/">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2B2118">
<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
''')
