# utilidades.py
# Funciones que usa el programa principal (main.py)

import hashlib  # librería para convertir la contraseña en un hash


def validar_contrasena(contrasena):
    # Revisa los requisitos y regresa una lista con los errores
    errores = []
    tiene_mayuscula = False
    tiene_numero = False

    if len(contrasena) < 8:
        errores.append("Debe tener al menos 8 caracteres")

    # Revisamos cada letra de la contraseña
    for letra in contrasena:
        if letra.isupper():
            tiene_mayuscula = True
        elif letra.isdigit():
            tiene_numero = True

    if not tiene_mayuscula:
        errores.append("Debe tener al menos una mayúscula")
    if not tiene_numero:
        errores.append("Debe tener al menos un número")

    return errores


def generar_hash(texto):
    # Convierte el texto en un hash (código que no se puede regresar al original)
    return hashlib.sha256(texto.encode()).hexdigest()


def verificar_login(contrasena_ingresada, hash_guardado):
    # Compara el hash de lo escrito con el hash guardado
    return generar_hash(contrasena_ingresada) == hash_guardado
