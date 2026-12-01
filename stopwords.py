stopwords = {
    "de", "la", "que", "el", "en",
    "y", "a", "los", "del", "se",
    "las", "por", "un", "para", "con",
    "no", "una", "su", "al", "es",
    "lo", "como", "mas", "pero", "sus",
    "le", "ya", "o", "este", "si",
    "porque", "esta", "entre", "cuando",
    "muy", "sin", "sobre", "también",
    "me", "mi", "te", "tu", "nos",
    "han", "son", "fue", "ser", "él"
}


def eliminar_stopwords(tokens):
    """Devuelve lista nueva sin las palabras vacias."""
    filtradas = []
    for palabra in tokens:
        if palabra not in stopwords:
            filtradas.append(palabra)
    return filtradas
