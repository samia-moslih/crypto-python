"""Fonctions utilitaires partagées : nombres premiers, inverse modulaire, découpage en blocs.

Projet pédagogique : ces implémentations servent à comprendre les algorithmes,
elles ne doivent PAS être utilisées pour protéger de vraies données.
"""
import secrets

PETITS_PREMIERS = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def pgcd(a, b):
    """Algorithme d'Euclide."""
    while b:
        a, b = b, a % b
    return a


def inverse_modulaire(a, m):
    """Inverse de a modulo m (algorithme d'Euclide étendu)."""
    if pgcd(a, m) != 1:
        raise ValueError("a n'est pas inversible modulo m")
    r0, r1 = m, a % m
    t0, t1 = 0, 1
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    return t0 % m


def est_probablement_premier(n, tours=40):
    """Test de Miller-Rabin."""
    if n < 2:
        return False
    for p in PETITS_PREMIERS:
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(tours):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def generer_premier(bits):
    """Génère un nombre premier de `bits` bits."""
    while True:
        n = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if est_probablement_premier(n):
            return n


def generer_premier_sophie_germain(bits):
    """Génère un premier sûr p = 2q + 1 avec q premier (utile pour Diffie-Hellman et ElGamal)."""
    while True:
        q = generer_premier(bits - 1)
        p = 2 * q + 1
        if est_probablement_premier(p):
            return p


def trouver_generateur(p):
    """Trouve un générateur de (Z/pZ)* quand p est un premier sûr (p = 2q + 1)."""
    q = (p - 1) // 2
    while True:
        g = secrets.randbelow(p - 3) + 2
        if pow(g, 2, p) != 1 and pow(g, q, p) != 1:
            return g


def octets_vers_blocs(donnees, taille):
    """Découpe des octets en blocs de `taille` octets et les convertit en entiers.
    Retourne (liste d'entiers, longueur du dernier bloc)."""
    blocs = [donnees[i:i + taille] for i in range(0, len(donnees), taille)]
    dernier = len(blocs[-1]) if blocs else 0
    return [int.from_bytes(b, "big") for b in blocs], dernier


def blocs_vers_octets(entiers, taille, longueur_dernier):
    """Opération inverse de octets_vers_blocs."""
    morceaux = []
    for i, m in enumerate(entiers):
        longueur = longueur_dernier if i == len(entiers) - 1 else taille
        morceaux.append(m.to_bytes(longueur, "big"))
    return b"".join(morceaux)
