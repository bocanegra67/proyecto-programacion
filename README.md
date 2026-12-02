# Mini-Pipeline de Analisis de Texto (NLP Basico)

Proyecto final de Programacion I en Python.

## Como usarlo
1. Ejecutar `python main.py`
2. Elegir un archivo `.txt` (por ejemplo `prueba.txt`)
3. El programa muestra el reporte en la terminal

## Archivos
- `main.py`: punto de entrada, solo llama a los modulos
- `lector_archivo.py`: elige y lee el archivo de texto
- `estadisticas.py`: palabras, caracteres, oraciones y promedios
- `nlp.py`: limpieza, tokenizacion, stop words con set, TTR y top 5
- `sentimiento.py`: diccionario de polaridad y puntaje acumulado
- `reporte.py`: imprime los resultados

## Limitaciones
El analisis de sentimiento solo usa un diccionario pequeño de palabras,
asi que no entiende sarcasmo ni contexto. Los resultados son orientativos
y no deben usarse para juzgar a personas. El programa no guarda ni envia
el texto que se analiza.
