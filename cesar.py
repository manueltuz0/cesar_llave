# Cifrado César usando matriz del alfabeto

# Matriz del alfabeto
matriz = [
    ['a','b','c','d','e','f','g','h','i','j','k','l','m',
     'n','o','p','q','r','s','t','u','v','w','x','y','z']
]

while True:

    print("\n------ MENÚ CIFRADO CÉSAR ------")
    print("1. Cifrar mensaje")
    print("2. Descifrar con llave")
    print("3. Descifrar sin llave (fuerza bruta)")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    # ---------------- CIFRAR ----------------
    if opcion == "1":

        mensaje = input("Ingrese el mensaje a cifrar: ").lower()
        k = int(input("Ingrese la llave de desplazamiento (k): "))

        mensaje_cifrado = ""

        for letra in mensaje:
            if letra in matriz[0]:
                posicion = matriz[0].index(letra)
                nueva_posicion = (posicion + k) % 26
                mensaje_cifrado += matriz[0][nueva_posicion]
            else:
                mensaje_cifrado += letra

        print("Mensaje cifrado:", mensaje_cifrado)

    # ---------------- DESCIFRAR CON LLAVE ----------------
    elif opcion == "2":

        mensaje = input("Ingrese el mensaje a descifrar: ").lower()
        k = int(input("Ingrese la llave de desplazamiento (k): "))

        mensaje_descifrado = ""

        for letra in mensaje:
            if letra in matriz[0]:
                posicion = matriz[0].index(letra)
                nueva_posicion = (posicion - k) % 26
                mensaje_descifrado += matriz[0][nueva_posicion]
            else:
                mensaje_descifrado += letra

        print("Mensaje descifrado:", mensaje_descifrado)

    # ---------------- FUERZA BRUTA ----------------
    elif opcion == "3":

        mensaje = input("Ingrese el mensaje cifrado: ").lower()

        print("\nIntentando todas las posibles llaves...\n")

        for k in range(26):

            mensaje_descifrado = ""

            for letra in mensaje:
                if letra in matriz[0]:
                    posicion = matriz[0].index(letra)
                    nueva_posicion = (posicion - k) % 26
                    mensaje_descifrado += matriz[0][nueva_posicion]
                else:
                    mensaje_descifrado += letra

            print("Llave", k, ":", mensaje_descifrado)

    # ---------------- SALIR ----------------
    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción no válida. Intente nuevamente.")