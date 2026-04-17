# cerradura.py — Algoritmo CERRADURA (Closure) para ítems LR(0)

from models import Item, Grammar


def cerradura(items: set, grammar: Grammar) -> set:
    """
    Calcula la cerradura de un conjunto de ítems LR(0).

    Regla: si A → α·Bβ está en J y B → γ es una producción,
           agregar B → ·γ mientras haya nuevos ítems.
    """
    print("\n" + "="*50)
    print("CERRADURA")
    print("Entrada:")
    for item in items:
        print(f"  {item}")

    J = set(items)

    changed = True
    while changed:
        changed = False
        nuevos = set()

        for item in list(J):
            B = item.symbol_after_dot()

            if B and grammar.is_non_terminal(B):
                for gamma in grammar.productions[B]:
                    nuevo = Item(B, gamma, dot=0)
                    if nuevo not in J:
                        print(f"\n  '{item}'  →  símbolo tras · = '{B}'")
                        print(f"  Agregando: {nuevo}")
                        nuevos.add(nuevo)
                        changed = True

        J |= nuevos

    print("\n" + "-"*50)
    print("Cerradura completa:")
    for item in sorted(J, key=str):
        print(f"  {item}")
    print("-"*50)
    return J
