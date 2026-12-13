# La.Pe Traslochi – sito vetrina

Sito Django di una sola pagina, senza database.

## Avvio in locale

    ./venv/bin/python manage.py runserver 8055

Poi apri http://127.0.0.1:8055

## Dove cambiare le cose

- testi, numeri di telefono, crediti foto: `sito/contenuti.py`
- foto e logo: `sito/static/sito/img/`
- colori e aspetto: `sito/static/sito/stile.css`

## Test

    ./venv/bin/python manage.py test sito

## Messa online (Heroku, app `lapetraslochi`)

    git push origin main     # GitHub
    git push heroku main     # pubblica il sito

Heroku installa i pacchetti e raccoglie i file statici da solo. Per un dominio proprio:
`heroku config:set DJANGO_ALLOWED_HOSTS="dominio.it,www.dominio.it" -a lapetraslochi`
