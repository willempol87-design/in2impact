# In2Impact

Website van In2Impact (in2impact.nl): AERIUS-, MKI- en MPG-berekeningen. Inzicht in impact.

Statische site, gehost via GitHub Pages. Foto's: Unsplash (Unsplash License). Lettertype Mulish (SIL Open Font License), lokaal gehost.

## Teksten aanpassen

Alle pagina's worden gegenereerd. Pas de teksten aan in `bron/paginas.py` en draai daarna:

    python3 bron/build.py

Dat schrijft alle `index.html`-bestanden en `sitemap.xml` opnieuw. Prijzen voor de kostenpagina staan bovenaan `bron/paginas.py` in `PRIJZEN`.
Stijl: `assets/site.css`. Formulier: `assets/contact.js`.
