import lector
import estadisticas
import limpieza
import stopwords
import sentimiento
import reporte

def main():
    ruta = lector.seleccionar_archivo()
    texto = lector.leer_archivo(ruta)
    limpio = limpieza.limpiar_texto(texto)
    tokens = limpieza.tokenizar(limpio)
    filtrados = stopwords.eliminar_stopwords(tokens)
    basicas = {"palabras": estadisticas.contar_palabras(texto), "caracteres_con": estadisticas.contar_caracteres(texto),
               "caracteres_sin": estadisticas.contar_caracteres_sin_espacios(texto), "oraciones": estadisticas.contar_oraciones(texto),
               "prom_palabra": estadisticas.promedio_longitud_palabras(texto), "prom_oracion": estadisticas.promedio_longitud_oraciones(texto)}
    puntaje = sentimiento.calcular_puntuacion(filtrados)
    reporte.mostrar_reporte(basicas, limpieza.calcular_ttr(tokens), limpieza.palabras_mas_frecuentes(filtrados), puntaje, sentimiento.clasificacion_sentimiento(puntaje))

if __name__ == "__main__":
    main()