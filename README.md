# The Film of the Earth

An interactive time-lapse globe inspired by the time-lapse passage in Annie Dillard's *Pilgrim at Tinker Creek* ("Intricacy"). It runs from a molten planet through the breakup of Pangaea, the last ice age, the first cities and one sped-up year of seasons. Drag to rotate, pinch or scroll to zoom. Use the chapter strip to jump to major events. Playback speed options are ¼×, 1× and 4×. Press Space to play or pause, the arrow keys to move along the timeline, Home to restart, + or - to change speed, and F for full screen.

The whole thing is one self-contained file: open `index.html` in a browser, or serve it with GitHub Pages (Settings → Pages → deploy from `main`).

## Controls

- Drag the 3D globe to rotate it; use the mouse wheel or a two-finger pinch to zoom. The globe uses a higher-resolution spherical 3D mesh, an atmospheric rim, directional sunlight and a star field. NOAA ETOPO 2022 displaces the terrain mesh at 1.5× vertical exaggeration for visibility. The first frame is hidden until the correct opening-era texture has been rendered, so the present-day texture cannot flash during startup. No cloud layer is rendered. For the modern-year sequence it loads NASA Blue Marble: Next Generation monthly composites with shaded topography and bathymetry. These are 2004 satellite composites, not live imagery. A NOAA ETOPO 2022 elevation texture supplies the actual modern terrain and seafloor mesh displacement. During geological time, reconstructed coastlines are requested from the GPlates Web Service using the Zahirovic et al. (2022) model and cached in five-million-year steps. The original plate/sea-level rendering remains as a fallback.
- Select a chapter to jump to that point in the film.
- Set playback speed to ¼×, 1× or 4×.
- Press Space to play or pause, Left/Right to scrub, Home to restart, + or - to change speed, and F to toggle full screen.
- Switch between light and dark themes with the Theme button.

## Data

| What | Source |
|---|---|
| Modern surface imagery and shaded relief | [NASA Blue Marble: Next Generation](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-topography-bathymetry/), monthly 2004 composites; includes shaded topography and bathymetry |\n| Global elevation and bathymetry | [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model), 60-arc-second global surface grid, converted to a 24-bit RGB height texture for the globe mesh |\n| Deep-time reconstructed coastlines | [GPlates Web Service](https://gwsdoc.gplates.org/reconstruction/reconstruct-coastlines/), ZAHIROVIC2022 model (Zahirovic et al., 2022), sampled at ten-million-year intervals |\n| Deep-time coastline source | [Natural Earth](https://www.naturalearthdata.com/) 1:50m land, via the `world-atlas` npm package |
| Plate motions (0–250 Ma) | Matthews et al. (2016), *Global and Planetary Change*, rotation model (GK07 absolute frame) |
| Plate polygons | Müller et al. (2016), *Annual Review of Earth and Planetary Sciences*, static polygons |
| Sea level, 0–66 Ma | Miller et al. (2024), *Earth Systems and Society* |
| Sea level, 66–205 Ma | Haq (2014, 2017) and Haq & Ogg (2024), as bundled in [pyBacktrack](https://github.com/EarthByte/pyBacktrack) |

The rotation files and polygons come from [EarthByte/pygplates-course-solutions](https://github.com/EarthByte/pygplates-course-solutions); the sea-level curves from EarthByte/pyBacktrack. Please check each dataset's own license and citation requirements before redistributing.

## Not from data (simplified models)

- Continents are rigid present-day shapes, so drowned margins and ancient inland seas are not drawn. The NASA Blue Marble texture is used only for the 2024 seasonal sequence; it is not projected onto ancient geography.\n- NASA's Blue Marble texture contains shaded relief, but the globe does not yet use a measured elevation grid to displace every terrain vertex. The cloud layer is procedural, not a live satellite cloud observation.
- Ice-sheet outlines, vegetation colors, deserts and the seasonal cycle are hand-built approximations. Ice volume is derived from the real sea-level curve.
- City founding and abandonment dates are approximate.
- Plate rotations are sampled every 5 Myr and interpolated; sea level older than 205 Ma is held constant.
- The opening "molten planet" scene is symbolic.

## Rebuilding the embedded data

`index.html` embeds its data as compact arrays. The scripts in `scripts/` regenerate them: `rasterize_coastlines.js` (needs `world-atlas`, `topojson-client`, `@napi-rs/canvas`), `plate_rotations.py` (needs `numpy`, `shapely`) and `sea_level.py`.

## License

Add a license of your choice for the code. Data licenses are those of the sources above.
