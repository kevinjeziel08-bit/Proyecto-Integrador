# main.py
# Sistema de contraseñas (Ciberseguridad)

from utilidades import validar_contrasena, generar_hash, verificar_login

hash_guardado = ""  # aquí se guarda el hash de la contraseña
opcion = 0

while opcion != 3:
    print("\n=== SISTEMA DE CONTRASEÑAS ===")
    print("1. Crear contraseña")
    print("2. Iniciar sesión")
    print("3. Salir")

    # try/except por si escriben letras en vez de un número
    try:
        opcion = int(input("Elige una opción: "))
    except ValueError:
        print("Error: escribe solo un número.")
        opcion = 0
        continue

    if opcion == 1:
        # Pedir la contraseña hasta que sea válida
        valida = False
        while not valida:
            contrasena = input("Crea tu contraseña: ")
            errores = validar_contrasena(contrasena)

            if len(errores) == 0:
                valida = True
                hash_guardado = generar_hash(contrasena)
                print(f"Contraseña válida. Hash guardado: {hash_guardado}")
            else:
                print("Tu contraseña no es válida:")
                for error in errores:
                    print(f"- {error}")

    elif opcion == 2:
        if hash_guardado == "":
            print("Primero crea una contraseña (opción 1).")
        else:
            # Login con 3 intentos
            intentos = 0
            acceso = False
            while intentos < 3 and not acceso:
                contrasena = input("Ingresa tu contraseña: ")
                intentos += 1

                if verificar_login(contrasena, hash_guardado):
                    acceso = True
                    print("Acceso concedido. ¡Bienvenido!")
                else:
                    print(f"Contraseña incorrecta. Intentos restantes: {3 - intentos}")

            if not acceso:
                print("Cuenta bloqueada por demasiados intentos.")

    elif opcion == 3:
        print("Hasta luego.")

    else:
        print("Opción no válida.")
