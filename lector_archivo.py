import tkinter as tk
from tkinter import filedialog


def elegir_archivo():
    ventana = tk.Tk()
    ventana.withdraw()
    ruta = filedialog.askopenfilename(title="Selecciona un archivo de texto")
    ventana.destroy()
    return ruta


def leer_texto_archivo(ruta):
    if ruta == "":
        return ""
    archivo = open(ruta, "r", encoding="utf-8")
    contenido = archivo.read()
    archivo.close()
    return contenido


if __name__ == "__main__":
    ruta_elegida = elegir_archivo()
    texto_leido = leer_texto_archivo(ruta_elegida)
    print("Texto leido:")
    print(texto_leido)