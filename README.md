# Cryptographie en Python : Vigenère, Diffie-Hellman, RSA, ElGamal

Implémentations pédagogiques de quatre algorithmes de cryptographie, écrites en Python pur (sans bibliothèque externe). Je les avais d'abord étudiés et calculés à la main en cours ; ce projet les reprend en code pour vérifier mes calculs et mieux comprendre pourquoi ils fonctionnent.

**Projet d'apprentissage.** Ces implémentations n'utilisent pas de padding (RSA « textbook ») et ne sont pas protégées contre les attaques par canaux auxiliaires. Elles ne doivent pas être utilisées pour protéger de vraies données.

## Contenu

| Fichier | Contenu |
|---|---|
| `vigenere.py` | Chiffre de Vigenère (substitution polyalphabétique) |
| `diffie_hellman.py` | Échange de clés de Diffie-Hellman |
| `rsa.py` | Génération de clés, chiffrement et déchiffrement RSA |
| `elgamal.py` | Chiffrement ElGamal |
| `utils.py` | Euclide étendu, test de Miller-Rabin, génération de premiers, découpage en blocs |
| `test_all.py` | Tests automatiques (`unittest`) |

## Principe de chaque algorithme

**Vigenère** : chaque lettre est décalée selon la lettre correspondante de la clé répétée.
`C = (M + K) mod 26`

**Diffie-Hellman** : deux personnes obtiennent un secret commun sans l'envoyer.
`A = g^a mod p`, `B = g^b mod p`, secret `s = B^a = A^b = g^(ab) mod p`.
La sécurité repose sur la difficulté du logarithme discret.

**RSA** : `n = p·q`, `φ(n) = (p-1)(q-1)`, `e` premier avec `φ(n)`, `d = e⁻¹ mod φ(n)`.
Chiffrement `c = m^e mod n`, déchiffrement `m = c^d mod n`.
La sécurité repose sur la difficulté de factoriser `n`.

**ElGamal** : clé publique `h = g^x mod p`. Chiffrement `c1 = g^k`, `c2 = m·h^k mod p`. Déchiffrement `m = c2 · (c1^x)⁻¹ mod p`.
La sécurité repose aussi sur le logarithme discret.

## Utilisation

Python 3.8 ou plus récent.

```bash
git clone https://github.com/samia-moslih/crypto-python.git
cd crypto-python

python vigenere.py
python diffie_hellman.py
python rsa.py
python elgamal.py

python -m unittest test_all.py -v    # lancer les tests
```

Exemple de code :

```python
import rsa

pub, priv = rsa.generer_cles(1024)
chiffres, dernier = rsa.chiffrer_texte("Bonjour", pub)
print(rsa.dechiffrer_texte(chiffres, dernier, priv))   # Bonjour
```

## Exemples vérifiés à la main

Chaque fichier contient une démo avec de petits nombres, que l'on peut refaire à la main :

- **Vigenère** : `ATTACKATDAWN` avec la clé `LEMON` donne `LXFOPVEFRNHR`.
- **Diffie-Hellman** : `p = 23`, `g = 5`, `a = 4`, `b = 3` donne `A = 4`, `B = 10`, secret partagé `18`.
- **RSA** : `p = 61`, `q = 53`, `e = 17` donne `n = 3233`, `d = 2753` ; le message `65` devient `2790`, puis redevient `65`.
- **ElGamal** : `p = 23`, `g = 5`, `x = 6`, `m = 10`, `k = 3` donne `c1 = 10`, `c2 = 14` ; déchiffré : `10`.

Les tests automatiques vérifient ces valeurs, ainsi que le chiffrement et le déchiffrement avec de grandes clés générées aléatoirement.

## Ce que j'ai appris

- En cours, j'avais chiffré et déchiffré à la main avec ces quatre algorithmes. Les coder m'a permis de vérifier mes calculs et de retrouver les mêmes résultats avec de petits nombres.
- J'ai vu comment l'ordinateur calcule vite des puissances modulaires (`pow(a, b, n)`) avec de très grands nombres, ce qui est impossible à la main.
- J'ai compris concrètement le rôle de l'inverse modulaire (calcul de `d` dans RSA, déchiffrement d'ElGamal) et de l'algorithme d'Euclide étendu.
- J'ai vu que RSA, Diffie-Hellman et ElGamal ont besoin de très grands nombres premiers, et comment on peut en générer avec un test probabiliste.
- J'ai écrit des tests automatiques pour vérifier que chaque algorithme chiffre puis redonne bien le message d'origine.

## Pour aller plus loin

Ce sont des sujets que je n'ai pas encore étudiés et que je souhaite approfondir :

- Comprendre pourquoi RSA est utilisé avec un padding dans la pratique, et pourquoi la version simple de ce dépôt n'est pas sûre.
- Étudier comment on casse un chiffre de Vigenère quand on ne connaît pas la clé.
- Voir comment un attaquant peut s'intercaler dans un échange Diffie-Hellman (attaque de l'homme du milieu).
- Découvrir les signatures numériques.

## Auteure

Samia Moslih : étudiante en L3 Informatique (réseaux, systèmes et cybersécurité), Université Cadi Ayyad, Marrakech.
