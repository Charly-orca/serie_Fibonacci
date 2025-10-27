
# carlos_Alberto_ochoa
# 362
#  1. Se necesita diseñar un algoritmo que permita mostrar por
# pantalla una cantidad de elementos de la serie de Fibonacci, para esto se
# debe capturar un número entero positivo mayor que 1 por el teclado y
# esa debe ser la cantidad elementos a mostrar.

def mostrar_fibonacci():
    """
    Programa para mostrar una cantidad N de elementos de la serie de Fibonacci,
    donde N es ingresado por el usuario y debe ser mayor que 1.
    """

    n = 0  # Inicializamos la variable que contendrá la cantidad de elementos

    # 1. CAPTURA Y VALIDACIÓN DE LA ENTRADA (Uso de 'while', 'if-else', 'operadores relacionales')
    # Usamos un ciclo 'while' para asegurar que el usuario ingrese un dato válido.
    while True:
        try:
            n_str = input("Ingrese la cantidad de elementos a mostrar (debe ser un entero > 1): ")
            n = int(n_str)  # Convertimos la entrada a entero

            # Usamos 'if-else' y un operador relacional (>) para validar
            if n > 1:
                break  # Si el número es válido (mayor que 1), salimos del ciclo
            else:
                print(f"Error: El número {n} no es mayor que 1. Intente de nuevo.")

        except ValueError:
            print(f"Error: '{n_str}' no es un número entero válido. Intente de nuevo.")

    # 2. INICIALIZACIÓN DE LA SERIE
    # La serie de Fibonacci comienza con 0 y 1
    a = 0
    b = 1

    print(f"\n--- Los {n} primeros elementos de la serie de Fibonacci son: ---")

    # 3. CÁLCULO Y MUESTRA DE LA SERIE (Uso de 'for', 'if-elif-else', 'operadores aritméticos')

    # Usamos un ciclo 'for' que se repetirá 'n' veces (desde i=0 hasta i=n-1)
    for i in range(n):

        # Usamos condicionales para manejar los dos primeros números (casos base)
        # (Aquí usamos el operador relacional '==')
        if i == 0:
            print(a, end=" ")
        elif i == 1:
            print(b, end=" ")
        else:
            # Calculamos el siguiente elemento de la serie
            # (Aquí usamos el operador aritmético '+')
            siguiente = a + b

            print(siguiente, end=" ")

            # Actualizamos los valores 'a' y 'b' para la próxima iteración
            # 'a' toma el valor que tenía 'b'
            # 'b' toma el valor del nuevo elemento calculado
            a = b
            b = siguiente

    print("\n-------------------------------------------------------------")


# --- Ejecutar el programa ---
mostrar_fibonacci()