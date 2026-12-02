from lector_archivo import elegir_archivo, leer_texto_archivo
from estadisticas import analizar_estadisticas
from nlp import analizar_nlp
from sentimiento import analizar_sentimiento
from reporte import mostrar_reporte


def main():
    texto = leer_texto_archivo(elegir_archivo())
    if texto.strip() == "":
        print("No se selecciono un archivo o el archivo esta vacio.")
        return
    est = analizar_estadisticas(texto)
    nlp = analizar_nlp(texto)
    sen = analizar_sentimiento(texto)
    mostrar_reporte(est, nlp, sen)


main()
