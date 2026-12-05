Build an interactive 3D solar system as a single file, index.html, using three.js.

Requirements:
- Load three.js and its addons from a CDN with an import map, pinned to one version. No build step, no local assets, no image files: generate any textures in code (canvas).
- Sun with a glow, lighting the planets. Starfield background.
- All 8 planets with distinct looks, relative sizes and orbital speeds (scaled so everything is visible). Planets rotate on their axis.
- Earth has a Moon. Saturn has rings. An asteroid belt between Mars and Jupiter.
- Visible orbit lines and name labels for each body.
- OrbitControls: drag to rotate, scroll to zoom.
- Clicking a planet (or its name in a side list) makes the camera fly to it and follow it, and shows an info panel with facts (diameter, distance from Sun, orbital period, moons).
- Controls: simulation speed slider, pause/resume, toggle orbits, toggle labels, reset view.
- Responsive: fills the window, handles resize, usable on a narrow screen.
- Smooth animation, independent of frame rate.

Check your work: you cannot view images or screenshots here (no image input), so do not take or read screenshots. Check the JavaScript for syntax errors (for example, extract the module script and run `node --check`) and re-read the code for mistakes.
