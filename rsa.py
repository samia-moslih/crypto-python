"""RSA « manuel » (sans padding) à but pédagogique.

Génération : n = p*q, phi = (p-1)(q-1), e premier avec phi, d = e^-1 mod phi.
Chiffrement : c = m^e mod n.   Déchiffrement : m = c^d mod n.
"""
from utils import (generer_premier, inverse_modulaire, pgcd,
                   octets_vers_blocs, blocs_vers_octets)


def generer_cles(bits=1024, e=65537):
    """Retourne ((e, n), (d, n))."""
    while True:
        p = generer_premier(bits // 2)
        q = generer_premier(bits // 2)
        if p == q:
            continue
        phi = (p - 1) * (q - 1)
        if pgcd(e, phi) == 1:
            n = p * q
            d = inverse_modulaire(e, phi)
            return (e, n), (d, n)


def chiffrer_entier(m, cle_pub):
    e, n = cle_pub
    if not 0 <= m < n:
        raise ValueError("Le message doit vérifier 0 <= m < n")
    return pow(m, e, n)


def dechiffrer_entier(c, cle_priv):
    d, n = cle_priv
    return pow(c, d, n)


def chiffrer_texte(texte, cle_pub):
    """Chiffre du texte par blocs. Retourne (liste de chiffrés, longueur du dernier bloc)."""
    e, n = cle_pub
    taille = (n.bit_length() - 1) // 8
    blocs, dernier = octets_vers_blocs(texte.encode("utf-8"), taille)
    return [chiffrer_entier(m, cle_pub) for m in blocs], dernier


def dechiffrer_texte(chiffres, dernier, cle_priv):
    d, n = cle_priv
    taille = (n.bit_length() - 1) // 8
    blocs = [dechiffrer_entier(c, cle_priv) for c in chiffres]
    return blocs_vers_octets(blocs, taille, dernier).decode("utf-8")


def demo_petits_nombres():
    """Exemple à la main : p = 61, q = 53, e = 17."""
    p, q, e = 61, 53, 17
    n, phi = p * q, (p - 1) * (q - 1)
    d = inverse_modulaire(e, phi)
    m = 65
    c = pow(m, e, n)
    print(f"n = p*q = {n}, phi = {phi}, e = {e}, d = e^-1 mod phi = {d}")
    print(f"m = {m} -> c = m^e mod n = {c}")
    print(f"c^d mod n = {pow(c, d, n)}")


def demo_texte(bits=1024):
    pub, priv = generer_cles(bits)
    message = "Bonjour, ceci est un test RSA."
    chiffres, dernier = chiffrer_texte(message, pub)
    print(f"Clés de {bits} bits générées")
    print(f"Message déchiffré : {dechiffrer_texte(chiffres, dernier, priv)}")


if __name__ == "__main__":
    print("--- Petits nombres ---")
    demo_petits_nombres()
    print("\n--- Texte avec de grandes clés ---")
    demo_texte()
