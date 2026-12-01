# moralesrossbach.com

Sitio web de Morales Rossbach (nombre comercial de Neyra Fernandez Vega Asociados, S.C.).

- `index.html`, `mg-rent.html`, `aviso-de-privacidad.html`, `404.html`: páginas publicadas con GitHub Pages.
- `styles.css` y `assets/`: estilos, logos y fotografías.
- `_fuente/build.py`: generador de las páginas. Los textos se editan ahí y se vuelve a generar el sitio.
- `en/`, `pt/`, `it/`: versiones en inglés, portugués e italiano. Se generan con `python3 _fuente/traducir.py` a partir de las páginas en español; las traducciones están en `_fuente/i18n/`. El script avisa qué textos nuevos faltan por traducir.
