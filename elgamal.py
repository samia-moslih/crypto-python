"""Chiffrement ElGamal.

Clé privée : x.  Clé publique : (p, g, h = g^x mod p).
Chiffrement de m : choisir k aléatoire, c1 = g^k mod p, c2 = m * h^k mod p.
Déchiffrement : m = c2 * (c1^x)^-1 mod p.
"""
import secrets
from utils import (generer_premier_sophie_germain, trouver_generateur,
                   inverse_modulaire, octets_vers_blocs, blocs_vers_octets)


def generer_cles(bits=256):
    """Retourne ((p, g, h), x)."""
    p = generer_premier_sophie_germain(bits)
    g = trouver_generateur(p)
    x = secrets.randbelow(p - 3) + 2
    h = pow(g, x, p)
    return (p, g, h), x


def chiffrer_entier(m, cle_pub, k=None):
    p, g, h = cle_pub
    if not 0 <= m < p:
        raise ValueError("Le message doit vérifier 0 <= m < p")
    if k is None:
        k = secrets.randbelow(p - 3) + 2
    return pow(g, k, p), (m * pow(h, k, p)) % p


def dechiffrer_entier(c, x, p):
    c1, c2 = c
    s = pow(c1, x, p)
    return (c2 * inverse_modulaire(s, p)) % p


def chiffrer_texte(texte, cle_pub):
    p, g, h = cle_pub
    taille = (p.bit_length() - 1) // 8
    blocs, dernier = octets_vers_blocs(texte.encode("utf-8"), taille)
    return [chiffrer_entier(m, cle_pub) for m in blocs], dernier


def dechiffrer_texte(chiffres, dernier, x, p):
    taille = (p.bit_length() - 1) // 8
    blocs = [dechiffrer_entier(c, x, p) for c in chiffres]
    return blocs_vers_octets(blocs, taille, dernier).decode("utf-8")


def demo_petits_nombres():
    """Exemple à la main : p = 23, g = 5, x = 6, m = 10, k = 3."""
    p, g, x, m, k = 23, 5, 6, 10, 3
    h = pow(g, x, p)
    c1, c2 = chiffrer_entier(m, (p, g, h), k=k)
    print(f"p = {p}, g = {g}, x = {x}, h = g^x mod p = {h}")
    print(f"m = {m}, k = {k} -> c1 = {c1}, c2 = {c2}")
    print(f"Déchiffré : {dechiffrer_entier((c1, c2), x, p)}")


def demo_texte(bits=256):
    pub, x = generer_cles(bits)
    message = "Bonjour, ceci est un test ElGamal."
    chiffres, dernier = chiffrer_texte(message, pub)
    print(f"Clés de {bits} bits générées")
    print(f"Message déchiffré : {dechiffrer_texte(chiffres, dernier, x, pub[0])}")


if __name__ == "__main__":
    print("--- Petits nombres ---")
    demo_petits_nombres()
    print("\n--- Texte avec de grandes clés ---")
    demo_texte()
