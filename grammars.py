# grammars.py — Gramáticas predefinidas (aumentadas)

from models import Grammar


def grammar_clase():
    """Gramática vista en clase: E → E+T | T, T → T*F | F, F → (E) | id"""
    return Grammar("E", {
        "E":  [["E", "+", "T"], ["T"]],
        "T":  [["T", "*", "F"], ["F"]],
        "F":  [["(", "E", ")"], ["id"]],
    })


def grammar1():
    """Gramática 1: S → SS+ | SS* | a"""
    return Grammar("S", {
        "S":  [["S", "S", "+"], ["S", "S", "*"], ["a"]],
    })


def grammar2():
    """Gramática 2: S → (S) | ε"""
    return Grammar("S", {
        "S":  [["(", "S", ")"], []],
    })


def grammar3():
    """Gramática 3: S → L, L → aL | a"""
    return Grammar("S", {
        "S":  [["L"]],
        "L":  [["a", "L"], ["a"]],
    })
