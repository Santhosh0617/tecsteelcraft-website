# Tec Steel Craft website

New one-page website for Tec Steel Craft, Chennai (gate manufacturers).

- `index.html`: the live site (v1). One self-contained file: styles, script and drawings are all inside it.
- `versions/`: every version, each runnable on its own (`versions/v1/`, `versions/v2/`), listed at `versions/index.html`. v2 needs its `lenis.min.js` (smooth scrolling, MIT licence) beside it.
- `tools/download-media.sh`: downloads every photo and video the site uses from the old tecsteelcraft.com into `media/original/` (run once on a Mac).
- `tools/convert-media.py`: turns `media/original/` into WebP photos (`media/thumb`, `media/full`), 720p videos (`media/video`) and poster frames (`media/poster`).

The page loads the converted files from `media/`, and falls back to the old tecsteelcraft.com files for any that are missing. `media/original/` is not committed (see `.gitignore`).

## Contact details used
+91 73587 66631 · info@tecsteelcraft.com · No. 30/2, Sivaramaiyar Street, Chettiyar Agaram, Chennai 600 077 · instagram.com/tecsteelcraft
Trichy showroom: Caussanel Complex, 1/2 & 1/3, Amarar Jeeva Street, G-Corner Service Road, Ranjithapuram, TVS Tollgate, Trichy 620 020
