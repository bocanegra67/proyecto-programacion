import tkinter as tk
from tkinter import filedialog


def elegir_archivo():
    try:
        ventana = tk.Tk()
        ventana.withdraw()
        ruta = filedialog.askopenfilename(title="Selecciona un archivo de texto")
        ventana.destroy()
    except Exception:
        # si no abre la ventana se pide la ruta escrita
        ruta = input("Escribe la ruta del archivo: ")
    return ruta


def leer_texto_archivo(ruta):
    if not ruta:
        return ""
    try:
        archivo = open(ruta, "r", encoding="utf-8")
        contenido = archivo.read()
        archivo.close()
    except UnicodeDecodeError:
        # algunos archivos de bloc de notas no vienen en utf-8
        archivo = open(ruta, "r", encoding="latin-1")
        contenido = archivo.read()
        archivo.close()
    except FileNotFoundError:
        print("No se encontro el archivo.")
        contenido = ""
    return contenido
