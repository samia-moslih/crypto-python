"""Tests automatiques : python -m unittest test_all.py -v"""
import unittest
import vigenere, diffie_hellman, rsa, elgamal
from utils import inverse_modulaire, est_probablement_premier


class TestUtils(unittest.TestCase):
    def test_inverse(self):
        self.assertEqual((3 * inverse_modulaire(3, 11)) % 11, 1)

    def test_premiers(self):
        self.assertTrue(est_probablement_premier(97))
        self.assertFalse(est_probablement_premier(91))


class TestVigenere(unittest.TestCase):
    def test_exemple_classique(self):
        self.assertEqual(vigenere.chiffrer("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR")

    def test_aller_retour(self):
        msg = "Rendez-vous a midi, Marrakech !"
        self.assertEqual(vigenere.dechiffrer(vigenere.chiffrer(msg, "cle"), "cle"), msg)


class TestDH(unittest.TestCase):
    def test_exemple_main(self):
        p, g = 23, 5
        A, B = diffie_hellman.cle_publique(g, 4, p), diffie_hellman.cle_publique(g, 3, p)
        self.assertEqual((A, B), (4, 10))
        self.assertEqual(diffie_hellman.secret_partage(B, 4, p), 18)
        self.assertEqual(diffie_hellman.secret_partage(A, 3, p), 18)

    def test_grands_nombres(self):
        p, g = diffie_hellman.generer_parametres(64)
        a, b = diffie_hellman.cle_privee(p), diffie_hellman.cle_privee(p)
        A, B = diffie_hellman.cle_publique(g, a, p), diffie_hellman.cle_publique(g, b, p)
        self.assertEqual(diffie_hellman.secret_partage(B, a, p), diffie_hellman.secret_partage(A, b, p))


class TestRSA(unittest.TestCase):
    def test_exemple_main(self):
        self.assertEqual(pow(65, 17, 3233), 2790)
        self.assertEqual(pow(2790, 2753, 3233), 65)

    def test_texte(self):
        pub, priv = rsa.generer_cles(512)
        msg = "Test RSA avec accents : é à ç"
        ch, dernier = rsa.chiffrer_texte(msg, pub)
        self.assertEqual(rsa.dechiffrer_texte(ch, dernier, priv), msg)


class TestElGamal(unittest.TestCase):
    def test_exemple_main(self):
        c = elgamal.chiffrer_entier(10, (23, 5, 8), k=3)
        self.assertEqual(c, (10, 14))
        self.assertEqual(elgamal.dechiffrer_entier(c, 6, 23), 10)

    def test_texte(self):
        pub, x = elgamal.generer_cles(128)
        msg = "Test ElGamal"
        ch, dernier = elgamal.chiffrer_texte(msg, pub)
        self.assertEqual(elgamal.dechiffrer_texte(ch, dernier, x, pub[0]), msg)


if __name__ == "__main__":
    unittest.main()
