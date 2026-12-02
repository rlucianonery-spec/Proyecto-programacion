def mostrar_reporte(basicas, ttr, frecuentes, puntaje, sentimiento):
    """
    basicas: diccionario con las estadísticas básicas
    ttr: número (diversidad léxica)
    frecuentes: lista de tuplas (palabra, veces)
    puntaje: puntaje acumulado de sentimiento
    sentimiento: 'Positivo', 'Neutro' o 'Negativo'
    """
    linea = "=" * 40

    print(linea)
    print("     REPORTE DE ANÁLISIS DE TEXTO")
    print(linea)

    print("\n--- Estadísticas básicas ---")
    print(f"Palabras totales:        {basicas['palabras']}")
    print(f"Caracteres (con espacios): {basicas['caracteres_con']}")
    print(f"Caracteres (sin espacios): {basicas['caracteres_sin']}")
    print(f"Oraciones:               {basicas['oraciones']}")
    print(f"Longitud prom. palabra:  {basicas['prom_palabra']:.2f}")
    print(f"Longitud prom. oración:  {basicas['prom_oracion']:.2f}")

    print("\n--- Métricas NLP ---")
    print(f"Diversidad léxica (TTR): {ttr:.3f}")
    print("Top 5 palabras más frecuentes:")
    posicion = 1
    for palabra, veces in frecuentes:
        print(f"  {posicion}. {palabra} ({veces})")
        posicion += 1

    print("\n--- Sentimiento ---")
    print(f"Puntaje acumulado: {puntaje}")
    print(f"Clasificación:     {sentimiento}")
    print(linea)
