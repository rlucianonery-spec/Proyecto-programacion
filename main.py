import lector
import estadisticas
import limpieza
import stopwords
import sentimiento
import reporte
def main():
    texto = lector.leer_archivo(lector.seleccionar_archivo())
    limpio = limpieza.limpiar_texto(texto)
    tokens = limpieza.tokenizar(limpio)
    filtrados = stopwords.eliminar_stopwords(tokens)
    palabras, oraciones = estadisticas.contar_palabras(limpio), estadisticas.contar_oraciones(texto)
    basicas = {"palabras": palabras, "caracteres_con": estadisticas.contar_caracteres(texto),
               "caracteres_sin": estadisticas.contar_caracteres_sin_espacios(texto), "oraciones": oraciones,
               "prom_palabra": estadisticas.promedio_longitud_palabras(limpio), "prom_oracion": estadisticas.promedio_longitud_oraciones(palabras, oraciones)}
    puntaje = sentimiento.calcular_puntuacion(filtrados)
    reporte.mostrar_reporte(basicas, estadisticas.calcular_ttr(tokens), estadisticas.palabras_frecuentes(filtrados), puntaje, sentimiento.clasificacion_sentimiento(puntaje))

if __name__ == "__main__":
    main()
