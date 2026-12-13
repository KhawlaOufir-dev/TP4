import math
import unittest
from formes import Forme, Cercle, Rectangle, Triangle, Carre


class TestFormes(unittest.TestCase):
    def test_forme_est_abstraite(self):
        with self.assertRaises(TypeError):
            Forme()

    def test_aire_cercle(self):
        self.assertAlmostEqual(Cercle(3).aire(), math.pi * 9)

    def test_aire_rectangle(self):
        self.assertEqual(Rectangle(4, 5).aire(), 20)

    def test_aire_triangle(self):
        self.assertEqual(Triangle(6, 2).aire(), 6)

    def test_carre_herit_de_rectangle(self):
        carre = Carre(4)
        self.assertIsInstance(carre, Rectangle)
        self.assertEqual(carre.aire(), 16)
        self.assertEqual(carre.largeur, carre.hauteur)

    def test_affichage(self):
        self.assertIn("Cercle", str(Cercle(2)))
        self.assertIn("aire :", str(Rectangle(2, 3)))


if __name__ == "__main__":
    unittest.main()
