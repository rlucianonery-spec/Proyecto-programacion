from tkinter import Tk
from tkinter.filedialog import askopenfilename


def seleccionar_archivo():
    ventana = Tk()
    ventana.withdraw()
    ruta = askopenfilename(
        title="Selecciona un archivo de texto",
        filetypes=[("Archivos de texto", "*.txt")]
    )
    ventana.destroy()
    return ruta


def leer_archivo(ruta):
    if not ruta:
        return ""
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            return archivo.read()
    except FileNotFoundError:
        return ""