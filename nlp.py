STOP_WORDS = {
    "el", "la", "los", "las", "un", "una", "unos", "unas",
    "de", "del", "al", "a", "en", "con", "por", "para", "sin",
    "y", "o", "pero", "que", "es", "son", "se", "su", "sus",
    "me", "te", "lo", "le", "les", "nos", "mi", "mis", "tu", "tus",
    "yo", "no", "si", "ya", "muy", "mas", "como", "este", "esta",
    "esto", "eso", "está", "estar", "hay", "ha", "fue", "ser", "porque"
}


def limpiar_y_tokenizar(texto):
    minusculas = texto.lower()
    limpio = ""
    # cualquier cosa que no sea letra o numero se cambia por espacio
    for caracter in minusculas:
        if caracter.isalnum():
            limpio = limpio + caracter
        else:
            limpio = limpio + " "
    return limpio.split()


def analizar_nlp(texto):
    tokens = limpiar_y_tokenizar(texto)
    total_tokens = len(tokens)
    if total_tokens == 0:
        return {"ttr": 0.0, "top_5": []}

    filtradas = []
    for palabra in tokens:
        if palabra not in STOP_WORDS:
            filtradas.append(palabra)

    unicas = set(tokens)
    ttr = round(len(unicas) / total_tokens, 2)

    conteo = {}
    for palabra in filtradas:
        if palabra in conteo:
            conteo[palabra] = conteo[palabra] + 1
        else:
            conteo[palabra] = 1

    # Ordenamos usando una lista sencilla de (cantidad, palabra)
    pares = []
    for palabra in conteo:
        pares.append((conteo[palabra], palabra))

    pares.sort(reverse=True)
    top_5 = []
    for cantidad, palabra in pares[:5]:
        top_5.append((palabra, cantidad))

    return {"ttr": ttr, "top_5": top_5}