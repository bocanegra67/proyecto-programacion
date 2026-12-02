def contar_oraciones(texto):
    oraciones = 0
    hay_letras = False
    for caracter in texto:
        if caracter.isalnum():
            hay_letras = True
        if caracter in ".!?" and hay_letras:
            oraciones = oraciones + 1
            hay_letras = False
    # si la ultima oracion no termina en punto tambien cuenta
    if hay_letras:
        oraciones = oraciones + 1
    return oraciones


def analizar_estadisticas(texto):
    palabras = texto.split()
    total_palabras = len(palabras)
    char_con = len(texto)
    char_sin = 0
    for caracter in texto:
        if caracter != " " and caracter != "\n" and caracter != "\t":
            char_sin = char_sin + 1
    oraciones = contar_oraciones(texto)

    letras = 0
    for palabra in palabras:
        for caracter in palabra:
            if caracter.isalnum():
                letras = letras + 1

    if total_palabras > 0:
        prom_palabra = round(letras / total_palabras, 2)
    else:
        prom_palabra = 0
    if oraciones > 0:
        prom_oracion = round(total_palabras / oraciones, 2)
    else:
        prom_oracion = 0

    return {
        "palabras": total_palabras,
        "char_con": char_con,
        "char_sin": char_sin,
        "oraciones": oraciones,
        "prom_palabra": prom_palabra,
        "prom_oracion": prom_oracion
    }
