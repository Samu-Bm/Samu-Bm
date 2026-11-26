# Scripts

## Radares
Edita `assets/skills.json` y `assets/langmix.json` (valores 0-100) y ejecuta:

    python scripts/radar.py --data assets/skills.json -o assets/radar
    python scripts/radar.py --data assets/langmix.json -o assets/radar-langs

## Tarjeta tech-stack
Genera `assets/tech-stack.svg` con los grupos e iconos definidos en el script:

    python scripts/techstack.py

Los iconos son PNG de `scripts/techstack/icons/` (96×96, fondo transparente); se incrustan
en el SVG como data URI para que GitHub los muestre.

## Banner animado / visual map (opcional)
1. Pon tu foto en `assets/source/portrait.png` (PNG/JPG, cabeza y hombros, buen contraste).
   Los iconos a los que se transforma el retrato van en `scripts/banner/logos/` como PNG o WebP
   (fondo transparente o blanco). El nombre del archivo no se muestra: solo se usa el orden
   alfabético, con `linux` siempre primero.
2. `pip install -r scripts/banner/requirements.txt`
3. `python scripts/banner/generate.py` (genera `assets/banner-dark.v9.svg` y `assets/banner-light.v9.svg`)
4. Añade el banner al principio del README:

       <a href="https://github.com/Samu-Bm">
         <picture>
           <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.v9.svg">
           <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.v9.svg">
           <img src="assets/banner-light.v9.svg" width="960" alt="Perfil de Samuel">
         </picture>
       </a>
