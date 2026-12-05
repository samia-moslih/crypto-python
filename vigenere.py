"""Chiffre de Vigenère (substitution polyalphabétique).

Chiffrement :   C_i = (M_i + K_(i mod |K|)) mod 26
Déchiffrement : M_i = (C_i - K_(i mod |K|)) mod 26
Seules les lettres A-Z / a-z sont chiffrées ; le reste (espaces, ponctuation) est conservé.
"""


def _decalages(cle):
    cle = [c for c in cle.upper() if c.isalpha()]
    if not cle:
        raise ValueError("La clé doit contenir au moins une lettre")
    return [ord(c) - ord("A") for c in cle]


def _transformer(texte, cle, sens):
    decalages = _decalages(cle)
    resultat, i = [], 0
    for c in texte:
        if "a" <= c <= "z" or "A" <= c <= "Z":
            base = ord("A") if c.isupper() else ord("a")
            d = decalages[i % len(decalages)] * sens
            resultat.append(chr((ord(c) - base + d) % 26 + base))
            i += 1
        else:
            resultat.append(c)
    return "".join(resultat)


def chiffrer(texte, cle):
    return _transformer(texte, cle, +1)


def dechiffrer(texte, cle):
    return _transformer(texte, cle, -1)


if __name__ == "__main__":
    message = "ATTACKATDAWN"
    cle = "LEMON"
    c = chiffrer(message, cle)
    print(f"Message : {message}")
    print(f"Clé     : {cle}")
    print(f"Chiffré : {c}")
    print(f"Déchiffré : {dechiffrer(c, cle)}")
