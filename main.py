from lector_archivo import elegir_archivo, leer_texto_archivo
from estadisticas import analizar_estadisticas
from nlp import analizar_nlp
from sentimiento import analizar_sentimiento


def main():
    texto = leer_texto_archivo(elegir_archivo())
    if texto.strip() == "":
        print("No se selecciono un archivo o el archivo esta vacio.")
        return
    est = analizar_estadisticas(texto)
    nlp = analizar_nlp(texto)
    sen = analizar_sentimiento(texto)
    print(f"Palabras: {est['palabras']} | Oraciones: {est['oraciones']}")
    print(f"Caracteres (con/sin espacios): {est['char_con']} / {est['char_sin']}")
    print(f"Promedios (palabra/oracion): {est['prom_palabra']} / {est['prom_oracion']}")
    print(f"TTR: {nlp['ttr']} | Top 5: {nlp['top_5']}")
    print(f"Sentimiento: {sen['sentimiento']} ({sen['puntaje']})")


if __name__ == "__main__":
    main()