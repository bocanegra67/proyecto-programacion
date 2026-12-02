from nlp import limpiar_y_tokenizar

POLARIDAD = {
    "bueno": 1, "buena": 1, "bien": 1, "feliz": 2, "alegre": 2,
    "gusta": 1, "gustando": 1, "encanta": 2, "emociona": 2, "amor": 2,
    "excelente": 2, "genial": 2, "increible": 2, "increíble": 2,
    "mejor": 1, "facil": 1, "fácil": 1, "divertido": 1, "contento": 1,
    "malo": -1, "mala": -1, "mal": -1, "triste": -2, "odio": -2,
    "terrible": -2, "horrible": -2, "peor": -1, "dificil": -1,
    "difícil": -1, "confunde": -1, "enojado": -2, "aburrido": -1,
    "miedo": -1, "problema": -1, "error": -1, "cansado": -1
}


def analizar_sentimiento(texto):
    palabras = limpiar_y_tokenizar(texto)
    puntaje = 0
    anterior = ""
    for palabra in palabras:
        if palabra in POLARIDAD:
            valor = POLARIDAD[palabra]
            # si dice "no me gusta" se invierte el valor
            if anterior == "no":
                valor = valor * -1
            puntaje = puntaje + valor
        if palabra != "me" and palabra != "te" and palabra != "se":
            anterior = palabra

    if puntaje > 0:
        sentimiento = "Positivo"
    elif puntaje < 0:
        sentimiento = "Negativo"
    else:
        sentimiento = "Neutro"

    return {"sentimiento": sentimiento, "puntaje": puntaje}
