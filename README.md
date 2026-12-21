# The Film of the Earth

An interactive time-lapse globe inspired by the time-lapse passage in Annie Dillard's *Pilgrim at Tinker Creek* ("Intricacy"). It runs from a molten planet through the breakup of Pangaea, the last ice age, the first cities and one sped-up year of seasons. Drag to rotate, pinch or scroll to zoom.

The whole thing is one self-contained file: open `index.html` in a browser, or serve it with GitHub Pages (Settings → Pages → deploy from `main`).

## Data

| What | Source |
|---|---|
| Coastlines | [Natural Earth](https://www.naturalearthdata.com/) 1:50m land, via the `world-atlas` npm package |
| Plate motions (0–250 Ma) | Matthews et al. (2016), *Global and Planetary Change*, rotation model (GK07 absolute frame) |
| Plate polygons | Müller et al. (2016), *Annual Review of Earth and Planetary Sciences*, static polygons |
| Sea level, 0–66 Ma | Miller et al. (2024), *Earth Systems and Society* |
| Sea level, 66–205 Ma | Haq (2014, 2017) and Haq & Ogg (2024), as bundled in [pyBacktrack](https://github.com/EarthByte/pyBacktrack) |

The rotation files and polygons come from [EarthByte/pygplates-course-solutions](https://github.com/EarthByte/pygplates-course-solutions); the sea-level curves from EarthByte/pyBacktrack. Please check each dataset's own license and citation requirements before redistributing.

## Not from data (simplified models)

- Continents are rigid present-day shapes, so drowned margins and ancient inland seas are not drawn.
- Ice-sheet outlines, vegetation colors, deserts and the seasonal cycle are hand-built approximations. Ice volume is derived from the real sea-level curve.
- City founding and abandonment dates are approximate.
- Plate rotations are sampled every 5 Myr and interpolated; sea level older than 205 Ma is held constant.
- The opening "molten planet" scene is symbolic.

## Rebuilding the embedded data

`index.html` embeds its data as compact arrays. The scripts in `scripts/` regenerate them: `rasterize_coastlines.js` (needs `world-atlas`, `topojson-client`, `@napi-rs/canvas`), `plate_rotations.py` (needs `numpy`, `shapely`) and `sea_level.py`.

## License

Add a license of your choice for the code. Data licenses are those of the sources above.
