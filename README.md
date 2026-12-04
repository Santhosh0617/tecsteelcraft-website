# Tec Steel Craft website (v1)

New one-page website for Tec Steel Craft, Chennai (gate manufacturers).

- `index.html`: the site. One self-contained file: styles, script and drawings are all inside it.
- `tools/download-media.sh`: downloads every photo and video the site uses from the old tecsteelcraft.com into `media/original/` (run once on a Mac).
- `tools/convert-media.py`: turns `media/original/` into WebP photos (`media/thumb`, `media/full`), 720p videos (`media/video`) and poster frames (`media/poster`).

The page loads the converted files from `media/`, and falls back to the old tecsteelcraft.com files for any that are missing. `media/original/` is not committed (see `.gitignore`).

## Contact details used
+91 73587 66631 · info@tecsteelcraft.com · No. 30/2, Sivaramaiyar Street, Chettiyar Agaram, Chennai 600 077 · instagram.com/tecsteelcraft
