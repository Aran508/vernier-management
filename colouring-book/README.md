# Cutie World colouring book

Finished files are in `output/`. To rebuild them:

    pip install reportlab pypdf pypdfium2 pillow numpy
    cd src && python3 build.py && python3 cover.py && python3 verify.py

`verify.py` also needs `pdffonts` and `pdfimages` (poppler-utils).
Fonts: Fredoka (SIL OFL) and Luckiest Guy (Apache 2.0); licences are in `src/fonts/`.
