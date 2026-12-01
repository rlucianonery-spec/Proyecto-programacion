def contar_palabras(texto):
    if not texto or not texto.strip():
        return 0
    return len(texto.split())


def contar_caracteres(texto):
    if not texto:
        return 0
    return len(texto)


def contar_caracteres_sin_espacios(texto):
    if not texto:
        return 0
    sin_espacios = texto.replace(" ", "").replace("\n", "").replace("\t", "")
    return len(sin_espacios)


def contar_oraciones(texto):
    if not texto or not texto.strip():
        return 0
    oraciones = 0
    for caracter in texto:
        if caracter in ".!?":
            oraciones += 1
    if oraciones == 0 and texto.strip():
        return 1
    return oraciones


def promedio_longitud_palabras(texto):
    palabras = texto.split() if texto else []
    if len(palabras) == 0:
        return 0.0
    total_letras = sum(len(palabra) for palabra in palabras)
    return round(total_letras / len(palabras), 2)


def promedio_longitud_oraciones(texto):
    total_palabras = contar_palabras(texto)
    total_oraciones = contar_oraciones(texto)
    if total_oraciones == 0:
        return 0.0
    return round(total_palabras / total_oraciones, 2)