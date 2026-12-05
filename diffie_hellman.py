"""Échange de clés de Diffie-Hellman.

Paramètres publics : un premier p et un générateur g.
Alice choisit a, envoie A = g^a mod p.  Bob choisit b, envoie B = g^b mod p.
Secret partagé : s = B^a mod p = A^b mod p = g^(ab) mod p.
"""
import secrets
from utils import generer_premier_sophie_germain, trouver_generateur


def generer_parametres(bits=256):
    p = generer_premier_sophie_germain(bits)
    g = trouver_generateur(p)
    return p, g


def cle_privee(p):
    return secrets.randbelow(p - 3) + 2


def cle_publique(g, a, p):
    return pow(g, a, p)


def secret_partage(cle_publique_autre, cle_privee_perso, p):
    return pow(cle_publique_autre, cle_privee_perso, p)


def demo_petits_nombres():
    """Exemple à la main : p = 23, g = 5, a = 4, b = 3."""
    p, g, a, b = 23, 5, 4, 3
    A, B = cle_publique(g, a, p), cle_publique(g, b, p)
    print(f"p = {p}, g = {g}")
    print(f"Alice : a = {a}, A = g^a mod p = {A}")
    print(f"Bob   : b = {b}, B = g^b mod p = {B}")
    print(f"Secret côté Alice : B^a mod p = {secret_partage(B, a, p)}")
    print(f"Secret côté Bob   : A^b mod p = {secret_partage(A, b, p)}")


def demo_grands_nombres(bits=256):
    p, g = generer_parametres(bits)
    a, b = cle_privee(p), cle_privee(p)
    A, B = cle_publique(g, a, p), cle_publique(g, b, p)
    sa, sb = secret_partage(B, a, p), secret_partage(A, b, p)
    print(f"p ({bits} bits) généré, secrets identiques : {sa == sb}")


if __name__ == "__main__":
    print("--- Petits nombres ---")
    demo_petits_nombres()
    print("\n--- Grands nombres ---")
    demo_grands_nombres()
