import unittest
from contextlib import redirect_stdout
from io import StringIO
from animaux import Animal, Chien, Chat, Vache, Robot, faire_parler


class TestAnimaux(unittest.TestCase):
    def test_animaux_parlent(self):
        self.assertEqual(Chien().parler(), "Ouaf !")
        self.assertEqual(Chat().parler(), "Miaou !")
        self.assertEqual(Vache().parler(), "Meuh !")

    def test_robot_illustre_le_duck_typing(self):
        robot = Robot()
        self.assertNotIsInstance(robot, Animal)
        self.assertEqual(robot.parler(), "Bonjour, je suis un robot !")

    def test_faire_parler(self):
        sortie = StringIO()
        with redirect_stdout(sortie):
            faire_parler(Vache())
        self.assertEqual(sortie.getvalue().strip(), "Meuh !")


if __name__ == "__main__":
    unittest.main()
