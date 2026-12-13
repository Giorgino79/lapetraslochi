from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase

from .contenuti import CONTATTI, SERVIZI


class HomeTest(SimpleTestCase):
    def test_home(self):
        risposta = self.client.get("/")
        self.assertContains(risposta, "Gli oggetti di una vita intera in mani sicure.")
        self.assertContains(risposta, 'id="contatti"')
        for contatto in CONTATTI:
            self.assertContains(risposta, f'href="tel:{contatto["tel"]}"')
        for servizio in SERVIZI:
            self.assertContains(risposta, f'href="#{servizio["slug"]}"')
            self.assertContains(risposta, f'id="{servizio["slug"]}"')

    def test_ordine_servizi(self):
        self.assertEqual(
            [s["titolo"] for s in SERVIZI],
            ["Traslochi", "Montaggio e smontaggio mobili", "Sgomberi", "Sgrosso", "Trasporti dedicati"],
        )

    def test_immagini_presenti(self):
        cartella = Path(settings.BASE_DIR) / "sito" / "static" / "sito" / "img"
        for nome in ["hero.jpg", "logo.png", "icona.png"] + [s["foto"] for s in SERVIZI] + [c["biglietto"] for c in CONTATTI]:
            self.assertTrue((cartella / nome).is_file(), nome)
