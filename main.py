# main.py — Menú interactivo para calcular cerraduras LR(0)

from models import Item, Grammar
from cerradura import cerradura
from grammars import grammar_clase, grammar1, grammar2, grammar3


# ── Helpers de entrada ────────────────────────────────────────

def pedir_items(grammar: Grammar) -> set:
    """Lee ítems del usuario. Formato: A -> alpha . beta"""
    print("\nIngresa ítems (escribe 'fin' para terminar).")
    print("Formato:  A -> alpha . beta   (usa . para el punto)\n")
    items = set()
    while True:
        linea = input("  Ítem: ").strip()
        if linea.lower() == "fin":
            break
        if "->" not in linea or "." not in linea:
            print("Formato incorrecto.")
            continue
        lhs, rhs_str = linea.split("->", 1)
        tokens = rhs_str.strip().split()
        dot = tokens.index(".")
        rhs = [t for t in tokens if t != "."]
        items.add(Item(lhs.strip(), rhs, dot))
    return items


def pedir_gramatica() -> Grammar:
    """Lee una gramática por teclado."""
    print("\nIngresa producciones (escribe 'fin' para terminar).")
    print("Formato:  A -> B C d   |   Para ε: A -> eps\n")
    prods = {}
    start = None
    while True:
        linea = input("  Producción: ").strip()
        if linea.lower() == "fin":
            break
        if "->" not in linea:
            print("Formato incorrecto.")
            continue
        lhs, rhs_str = linea.split("->", 1)
        lhs = lhs.strip()
        tokens = rhs_str.strip().split()
        rhs = [] if tokens == ["eps"] else tokens
        prods.setdefault(lhs, []).append(rhs)
        if start is None:
            start = lhs

    if start is None:
        print("No se ingresaron producciones.")
        return None
            
    return Grammar(start, prods)


# ── Flujo principal ───────────────────────────────────────────

GRAMMARS = {
    "1": ("Gramática de clase  (E' → E …)",        grammar_clase),
    "2": ("Gramática 1         (S → SS+ | SS* | a)", grammar1),
    "3": ("Gramática 2         (S → (S) | ε)",       grammar2),
    "4": ("Gramática 3         (S → L, L → aL | a)", grammar3),
    "5": ("Ingresar gramática propia",               None),
}


def menu():
    print("\n" + "="*50)
    print("  CERRADURA LR(0) — Diseño de Lenguajes")
    print("="*50)
    for k, (label, _) in GRAMMARS.items():
        print(f"  {k}. {label}")
    print("  0. Salir")
    return input("\n  Opción: ").strip()


def main():
    while True:
        op = menu()
        if op == "0":
            print("\n¡Hasta luego!\n")
            break
        if op not in GRAMMARS:
            print("Opción no válida.")
            continue

        label, factory = GRAMMARS[op]
        grammar = factory() if factory else pedir_gramatica()
        if not grammar:
            continue

        print(f"\n  No-terminales: {sorted(grammar.non_terminals)}")
        
        while True:
            print(f"\n  --- Opciones para: {label.split('(')[0].strip()} ---")
            print("  1. Calcular cerradura inicial automáticamente (I0)")
            print("  2. Demostrar ítem con punto en posición avanzada")
            print("  3. Ingresar ítem(s) manualmente")
            print("  0. Volver al menú principal")
            
            sub_op = input("\n  Opción: ").strip()
            
            if sub_op == "0":
                break
            elif sub_op == "1":
                # Ítem inicial, por ejemplo E' -> . E
                start_prod = grammar.productions[grammar.start][0]
                item_inicial = Item(grammar.start, start_prod, 0)
                cerradura({item_inicial}, grammar)
            elif sub_op == "2":
                # Demostrar punto en posición avanzada
                if op == "1":
                    # Gramática de clase: T -> T * . F
                    item = Item("T", ["T", "*", "F"], 2)
                elif op == "2":
                    # Gramática 1: S -> S . S +
                    item = Item("S", ["S", "S", "+"], 1)
                elif op == "3":
                    # Gramática 2: S -> ( . S )
                    item = Item("S", ["(", "S", ")"], 1)
                elif op == "4":
                    # Gramática 3: L -> a . L
                    item = Item("L", ["a", "L"], 1)
                else:
                    print("Para tu gramática propia, por favor usa la opción 3 (manual).")
                    continue
                cerradura({item}, grammar)
            elif sub_op == "3":
                items = pedir_items(grammar)
                if items:
                    cerradura(items, grammar)
            else:
                print("Opción no válida.")


if __name__ == "__main__":
    main()
