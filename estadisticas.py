def contar_palabras(texto_limpio):
    if not texto_limpio or not texto_limpio.strip():
        return 0
    return len(texto_limpio.split())


def contar_caracteres(texto):
    if not texto:
        return 0
    return len(texto)


def contar_caracteres_sin_espacios(texto):
    if not texto:
        return 0
    # split() separa por cualquier espacio, salto de línea o tabulador
    return len("".join(texto.split()))


def contar_oraciones(texto):
    if not texto or not texto.strip():
        return 0

    oraciones = 0
    hay_contenido = False

    for caracter in texto:
        if caracter in ".!?":
            if hay_contenido:
                oraciones += 1
                hay_contenido = False
        elif caracter.isalnum():
            hay_contenido = True

    # Texto que termina sin signo de cierre cuenta como una oración más
    if hay_contenido:
        oraciones += 1

    return oraciones


def promedio_longitud_palabras(texto_limpio):
    palabras = texto_limpio.split() if texto_limpio else []
    if len(palabras) == 0:
        return 0.0

    total_letras = 0
    for palabra in palabras:
        total_letras += len(palabra)

    return round(total_letras / len(palabras), 2)


def promedio_longitud_oraciones(total_palabras, total_oraciones):
    if total_oraciones == 0:
        return 0.0
    return round(total_palabras / total_oraciones, 2)


def calcular_ttr(tokens):
    """TTR = palabras únicas / palabras totales."""
    if len(tokens) == 0:
        return 0.0
    unicas = set(tokens)
    return len(unicas) / len(tokens)


def palabras_frecuentes(tokens, cantidad=5):
    """Regresa una lista de tuplas (palabra, veces) con las más repetidas."""
    conteo = {}
    for palabra in tokens:
        if palabra in conteo:
            conteo[palabra] += 1
        else:
            conteo[palabra] = 1

    resultado = []
    for _ in range(cantidad):
        if len(conteo) == 0:
            break
        mayor = None
        for palabra in conteo:
            if mayor is None or conteo[palabra] > conteo[mayor]:
                mayor = palabra
        resultado.append((mayor, conteo[mayor]))
        del conteo[mayor]

    return resultado
