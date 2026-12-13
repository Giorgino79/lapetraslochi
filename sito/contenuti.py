"""Testi del sito: si cambiano qui. L'ordine dei servizi è quello di menu e pagina."""

# Nei contatti si vede il biglietto da visita di ognuno; toccandolo si chiama.
CONTATTI = [
    {"nome": "Aristodemo", "telefono": "340 920 2686", "tel": "+393409202686",
     "biglietto": "biglietto-aristodemo.jpg"},
    {"nome": "Emanuele", "telefono": "333 955 6727", "tel": "+393339556727",
     "biglietto": "biglietto-emanuele.jpg"},
]

SERVIZI = [
    {
        "slug": "traslochi",
        "titolo": "Traslochi",
        "foto": "traslochi.jpg",
        "alt": "Scatoloni pronti per il trasloco in una stanza luminosa",
        "testo": "Traslochi di case e uffici: imballiamo, carichiamo, trasportiamo e consegniamo tutto "
                 "nella nuova sede, con cura per ogni oggetto.",
    },
    {
        "slug": "montaggio-smontaggio",
        "titolo": "Montaggio e smontaggio mobili",
        "foto": "montaggio.jpg",
        "alt": "Montaggio di un mobile seguendo le istruzioni",
        "testo": "Smontiamo i mobili prima del trasporto e li rimontiamo a destinazione: armadi, letti, "
                 "cucine e arredi da ufficio. Servizio disponibile anche da solo.",
    },
    {
        "slug": "sgomberi",
        "titolo": "Sgomberi",
        "foto": "sgomberi.jpg",
        "alt": "Cantina piena di scatole e oggetti da sgomberare",
        "testo": "Liberiamo cantine, soffitte, box, appartamenti e uffici. Ci occupiamo anche dello "
                 "smaltimento dei vecchi mobili.",
    },
    {
        "slug": "sgrosso",
        "titolo": "Sgrosso",
        "foto": "sgrosso.jpg",
        "alt": "Piccioni appollaiati alle finestre rotte di un edificio",
        "testo": "Pulizie di sgrosso in locali abbandonati, sottotetti e terrazzi: rimuoviamo sporco "
                 "accumulato, detriti e residui lasciati dai piccioni.",
    },
    {
        "slug": "trasporti-dedicati",
        "titolo": "Trasporti dedicati",
        "foto": "trasporti.jpg",
        "alt": "Facchini che spostano un pianoforte imballato",
        "testo": "Un mezzo e il personale di facchinaggio solo per te, per consegne e carichi "
                 "ingombranti o delicati: pianoforti, casseforti, macchinari, grandi arredi.",
    },
]

# Le foto hanno licenza Creative Commons: l'autore va citato (è in fondo alla pagina).
CREDITI_FOTO = [
    ("Apertura", "sunset_removals", "CC BY 2.0", "https://www.flickr.com/photos/128772241@N07/15576657311"),
    ("Traslochi", "naiaraback1", "CC BY 2.0", "https://www.flickr.com/photos/128359034@N07/17233058042"),
    ("Montaggio", "nenadstojkovicart", "CC BY 2.0", "https://www.flickr.com/photos/202846129@N03/54551263603"),
    ("Sgomberi", "Paulo O", "CC BY 2.0",
     "https://commons.wikimedia.org/wiki/File:Basement_mess_(46920305015).jpg"),
    ("Sgrosso", "Ben Sutherland", "CC BY 2.0", "https://www.flickr.com/photos/60179301@N00/4637924603"),
    ("Trasporti dedicati", "Gerd Eichmann", "CC BY-SA 4.0",
     "https://commons.wikimedia.org/wiki/File:Piaono-Transport-12-Fluegel_auf_Balkon-1994-gje.jpg"),
]
