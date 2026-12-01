import string


def limpiar_texto(texto):
    """
    Convierte el texto a minusculas y elimina
    los signos de puntuacion.
    """
    if not isinstance(texto, str):
        return ""

    texto = texto.lower()
    signos = string.punctuation + "¡¿«»…—–“”‘’"

    for signo in signos:
        texto = texto.replace(signo, " ")

    texto = " ".join(texto.split())
    return texto


def tokenizar(texto):
    """
    Divide el texto en una lista de palabras.
    """
    if not isinstance(texto, str) or not texto.strip():
        return []

    palabras = texto.split()
    return palabras