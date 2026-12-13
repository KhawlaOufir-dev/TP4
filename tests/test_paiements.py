import unittest
from paiements import Paiement, CarteBancaire, PayPal, Crypto, traiter_paiements


class TestPaiements(unittest.TestCase):
    def setUp(self):
        self.moyens = [
            CarteBancaire("Amina", "123456789012"),
            PayPal("amina@example.com"),
            Crypto("0x123456789abcdef", "ETH"),
        ]

    def test_paiement_est_abstrait(self):
        with self.assertRaises(TypeError):
            Paiement()

    def test_trois_moyens_de_paiement(self):
        for moyen in self.moyens:
            resultat = moyen.payer(100)
            self.assertIn("100.00 DH", resultat)
            self.assertIn("simulé", resultat)

    def test_traitement_polymorphique(self):
        resultats = traiter_paiements(self.moyens, 50)
        self.assertEqual(len(resultats), 3)
        self.assertTrue(all("50.00 DH" in r for r in resultats))

    def test_montants_invalides(self):
        for moyen in self.moyens:
            with self.subTest(moyen=type(moyen).__name__):
                for montant in (0, -10, float("inf"), float("nan")):
                    with self.assertRaises(ValueError):
                        moyen.payer(montant)

    def test_donnees_invalides(self):
        with self.assertRaises(ValueError):
            CarteBancaire("Amina", "abc")
        with self.assertRaises(ValueError):
            PayPal("adresse-invalide")
        with self.assertRaises(ValueError):
            Crypto("wallet", "DOGE")


if __name__ == "__main__":
    unittest.main()
