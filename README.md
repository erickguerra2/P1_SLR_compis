# CERRADURA LR(0) — Diseño de Lenguajes

Este programa es una implementación en Python del algoritmo de "CERRADURA" (Closure) para ítems LR(0), fundamental para construir autómatas LR(0) en el análisis sintáctico ascendente de los compiladores. Permite seleccionar gramáticas y calcula automáticamente todos los ítems que forman parte de la cerradura de un ítem inicial o de cualquier ítem con el punto en distintas posiciones.

## 📺 Video Explicativo
[¡Haz clic aquí para ver la explicación detallada del programa en YouTube!](https://youtu.be/TAwaLtfwhYU)

## 📖 Gramáticas Predefinidas

El programa incorpora las siguientes gramáticas listas para ser puestas a prueba:

1. **Gramática de la clase**:
   - `E → E+T | T`
   - `T → T*F | F`
   - `F → (E) | id`
2. **Gramática 1**: `S → SS+ | SS* | a`
3. **Gramática 2**: `S → (S) | ε`
4. **Gramática 3**: `S → L` y `L → aL | a`

*(Por medio de la Opción 5 del menú, el sistema también te permite ingresar y evaluar tu propia gramática).*

## 🚀 Cómo usar el programa

1. Ejecuta el archivo principal desde tu consola, intérprete o terminal:
   ```bash
   python main.py
   ```
2. Aparecerá el menú principal. Puedes escribir un número del `1` al `4` para cargar alguna de las gramáticas matemáticas predefinidas mencionadas arriba, o seleccionar la opción `5` para escribir tus propias producciones.
3. Una vez dentro de la gramática seleccionada, tendrás tres opciones de ejecución:
   - **Opción 1 [Automática]**: El programa toma el primer símbolo e infiere el ítem inicial automáticamente (Ejemplo: `E' -> . E`) calculando la cerradura completa del Estado I0 de forma demostrativa.
   - **Opción 2 [Automática]**: Demuestra que el algoritmo funciona correctamente con el punto en otra posición del ítem, inyectando un ambiente de prueba donde el punto le antecede a un no-terminal en medio del cuerpo (ej. calcula la cerradura de `T -> T * . F`).
   - **Opción 3 [Manual]**: Escribes libremente el ítem que desees evaluar mediante el formato `A -> alfa . beta`, por ejemplo: `E -> E + . T` asegurándote de usar bien los espacios y las flechas.
