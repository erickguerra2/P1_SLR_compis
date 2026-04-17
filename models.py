# models.py — Estructuras de datos: Item LR(0) y Gramática


class Item:
    """Ítem LR(0): A → α·β  (dot = posición del punto)"""

    def __init__(self, lhs: str, rhs: list, dot: int = 0):
        self.lhs = lhs
        self.rhs = rhs
        self.dot = dot

    def symbol_after_dot(self):
        """Símbolo justo después del punto, o None si está al final."""
        return self.rhs[self.dot] if self.dot < len(self.rhs) else None

    def __str__(self):
        rhs = list(self.rhs)
        rhs.insert(self.dot, "·")
        return f"{self.lhs} → {''.join(rhs) or 'ε'}"

    def __eq__(self, other):
        return (self.lhs, self.rhs, self.dot) == (other.lhs, other.rhs, other.dot)

    def __hash__(self):
        return hash((self.lhs, tuple(self.rhs), self.dot))

    def __repr__(self):
        return str(self)


class Grammar:
    """Gramática aumentada: {no-terminal → [[símbolo, ...], ...]}"""

    def __init__(self, start: str, productions: dict):
        if not start.endswith("'"):
            aug = start + "'"
            self.productions = {aug: [[start]], **productions}
            self.start = aug
        else:
            self.productions = productions
            self.start = start
            
        self.non_terminals = set(self.productions.keys())

    def is_non_terminal(self, symbol: str) -> bool:
        return symbol in self.non_terminals
