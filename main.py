"""
Programme permettant de vérifier si une chaîne de caractères est un palindrome.
Contient une fonction ispalindrome() et une fonction main() pour les tests.
"""

import unicodedata
import re


def ispalindrome(s: str) -> bool:
    """
    Vérifie si une chaîne de caractères est un palindrome.
    Ignore la casse, les accents, les espaces et la ponctuation.

    Args:
        s (str): chaîne à tester

    Returns:
        bool: True si s est un palindrome, False sinon
    """
    # Normalisation : suppression des accents
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")

    # Mise en minuscules
    s = s.lower()

    # Suppression de tout ce qui n’est pas une lettre ou un chiffre
    s = re.sub(r"[^a-z0-9]", "", s)

    # Vérification du palindrome
    return s == s[::-1]


def main():
    """
    Fonction principale pour tester la fonction ispalindrome()
    sur quelques exemples simples.
    """
    test_strings = [
        "radar",
        "kayak",
        "level",
        "rotor",
        "civique",
        "deifie",
        "Tu l'as trop écrasé, César, ce Port-Salut",
        "Eh ! ça va, la vache ?",
        "Émile-Éric, notre valet, alla te laver ton ciré élimé",
        "A man, a plan, a canal : Panama",
        "Bonjour",
    ]

    for s in test_strings:
        print(f"{s} → {ispalindrome(s)}")


if __name__ == "__main__":
    main()
