def mostrar_reporte(est, nlp, sen):
    print("========== REPORTE DE TEXTO ==========")
    print("Palabras:", est["palabras"])
    print("Caracteres con espacios:", est["char_con"])
    print("Caracteres sin espacios:", est["char_sin"])
    print("Oraciones:", est["oraciones"])
    print("Longitud promedio de palabra:", est["prom_palabra"])
    print("Longitud promedio de oracion:", est["prom_oracion"], "palabras")
    print("--------------- NLP ---------------")
    print("Diversidad lexica (TTR):", nlp["ttr"])
    print("Top 5 palabras (sin stop words):")
    if len(nlp["top_5"]) == 0:
        print("  No hay palabras para mostrar")
    for palabra, cantidad in nlp["top_5"]:
        print("  " + palabra + ":", cantidad)
    print("----------- SENTIMIENTO -----------")
    print("Sentimiento:", sen["sentimiento"])
    print("Puntaje acumulado:", sen["puntaje"])
