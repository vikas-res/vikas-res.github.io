# Portfolio site

Live at https://vikas-res.github.io/profile/. GitHub Pages serves the HTML files in this folder.

- `tools/build.py`: all text, publications, updates and Google Scholar figures. Edit it, then run `python3 tools/build.py` to rebuild every page.
- `style.css`: colours and layout
- `script.js`: device drawing buttons and publication filter
- `favicon.png`, `apple-touch-icon.png`: site icon
- `photo.jpg`: portrait on the home page

To add an update, put a line at the top of the `news` list. To refresh the citation graph, change `SCHOLAR`, including its `read` date.

Photos are in `photos/`. The `shots` list in `tools/build.py` links them to updates by headline. Building needs Pillow (`pip install pillow`).
