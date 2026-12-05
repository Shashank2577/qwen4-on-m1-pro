Build a real-time black hole simulation as a single file, index.html.

Requirements:
- Runs in the browser with WebGL. Plain WebGL or three.js from a CDN (pin the version). No build step, no local assets, no image files: generate everything in code.
- Ray march light paths in a fragment shader so gravity really bends light (Schwarzschild black hole): event horizon shadow, photon ring, and gravitational lensing of a procedural starfield and nebula background.
- A glowing accretion disk with turbulent structure that rotates (faster near the center), seen lensed above and below the black hole.
- Relativistic effects on the disk: Doppler beaming (approaching side brighter and bluer) and gravitational redshift.
- Camera: drag to orbit, scroll or pinch to zoom, with a gentle automatic orbit when idle.
- Controls panel: disk brightness, disk size, simulation speed, ray march quality, toggles for accretion disk, Doppler effect and background stars, pause/resume, reset.
- A short info overlay explaining what is visible.
- Show frames per second. Keep it smooth on a laptop GPU (allow a lower render resolution).
- Responsive: fills the window, handles resize, usable on a narrow phone screen without controls covering each other.
- If WebGL is unavailable or a shader fails to compile, show the error on the page.

Work only inside the current directory, using relative paths.
Check your work: you cannot view images or screenshots here (no image input), so do not take or read screenshots. Check the JavaScript for syntax errors (for example, extract the script and run `node --check`) and carefully re-read the shader code for mistakes.
