# LILY | 3D Procedural Botanical Animation in Python

> **A cinematic 3D procedural animation of a bouquet of Oriental Lilies in a cut-crystal goblet.**
> Built from scratch with pure mathematical geometry in Python, rendered in vertical **9:16 (1080 x 1920)** for Instagram Reels, YouTube Shorts, and TikTok.

## Features & Visual Highlights

* **Procedural Botanical Geometry:** Parametric Bezier and spline curves generating petals, stamens, pistils, pollen anthers, and curling veins.
* **Cut-Crystal Goblet & Gold Band:** Ray-traced refraction highlights, caustic glints, and an ornate embossed gold collar.
* **Subsurface Scattering & Studio Lighting:** Soft organic light penetration through translucent petals with velvety shading.
* **Micro-Atmospheric Details:** Dewdrops with internal fresnel reflections, fallen satin folds, scattered petals, and dreamy background bokeh fairy lights.
* **9:16 Vertical Reel Format:** Native 1080 x 1920 at 30 FPS, optimized for short-form video playback.
* **Vercel Edge-Ready Showcase:** Static `public/` bundle configured in `vercel.json` for instant global CDN video delivery with HTTP byte-range streaming, interactive chapter scrubbing, playback speed control, and MP4 download.

## Story & Animation Progression

```text
 0.0s to  3.5s   Goblet & stems materialize; delicate vine curves trace into 3D space.
 3.5s to  8.0s   Petal meshes unfurl progressively with organic blooming curves.
 8.0s to 11.5s   Stamens and pistils form; dew crystals and fairy bokeh lights illuminate.
11.5s to 13.0s   Cinematic camera orbit around the fully bloomed bouquet in crystal glory.
```

## Repository Structure

```text
LILY/
├── public/
│   ├── index.html                        # Upgraded interactive showcase UI
│   ├── favicon.svg                       # Botanical SVG icon
│   └── lily_3d_botanical_animation.mp4   # 1080x1920 animation served via Vercel CDN
├── vercel.json                           # Static CDN, /video rewrite, range & cache headers
├── .vercelignore                         # Excludes offline Python render scripts from Vercel
├── app.py                                # Local FastAPI fallback server
├── generate_lily_animation.py            # Core procedural 3D math & render engine
├── requirements.txt                      # Lightweight web server dependencies
├── requirements-render.txt               # Offline rendering dependencies (numpy, opencv)
└── README.md                             # Project documentation
```

## Deploy to Vercel

This repository is pre-configured for zero-config static CDN deployment on Vercel:

1. Import `sumitsaraswat362/LILY` in the Vercel dashboard (or deploy with the Vercel CLI).
2. Vercel reads `vercel.json`, skips Python build bloat via `.vercelignore`, serves `public/index.html` at `/`, and streams `public/lily_3d_botanical_animation.mp4` directly from the Edge CDN with `Accept-Ranges: bytes` support (avoiding the 4.5 MB serverless payload limit).

## Local Web Server

```bash
pip install -r requirements.txt
python app.py
```

Open `http://localhost:10000` in your browser.

## Re-rendering the 3D Animation Locally

Ensure **Python 3.9+** and **FFmpeg** are installed:

```bash
pip install -r requirements-render.txt
python generate_lily_animation.py
```

## Technical Specifications

* **Resolution:** 1080 x 1920 (9:16 Vertical)
* **Frame Rate:** 30 FPS
* **Duration:** 13.0 Seconds
* **Output Format:** MP4 (H.264 / yuv420p)
* **Render Libraries:** NumPy, OpenCV (`cv2`), Multiprocessing, FFmpeg
* **Hosting:** Vercel Edge CDN (`vercel.json`) + FastAPI local server

## License

MIT License
