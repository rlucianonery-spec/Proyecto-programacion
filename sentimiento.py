positivas = {
    "bueno": 1, "buena": 1, "excelente": 2, "feliz": 2, "alegre": 1,
    "amor": 2, "genial": 2, "increíble": 2, "hermoso": 2, "hermosa": 2,
    "exito": 2, "éxito": 2, "gracias": 1, "mejor": 1, "fantástico": 2,
}

negativas = {
    "malo": -1, "mala": -1, "terrible": -2, "triste": -2, "odio": -2,
    "horrible": -2, "peor": -1, "fracaso": -2, "problema": -1,
    "dolor": -2, "miedo": -1, "feo": -1, "fea": -1, "pésimo": -2,
}


def calcular_puntuacion(tokens):
    """Suma la "calidad" de cada palabra encontrada en los diccionarios."""
    puntuacion = 0
    for palabra in tokens:
        if palabra in positivas:
            puntuacion += positivas[palabra]
        elif palabra in negativas:
            puntuacion += negativas[palabra]
    return puntuacion


def clasificacion_sentimiento(puntuacion):
    """regresa 'Positivo', 'Neutro' o 'Negativo' según el puntaje."""
    if puntuacion > 0:
        return "Positivo"
    if puntuacion < 0:
        return "Negativo"
    return "Neutro"
