def contar_titulos_filtrados(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen simultáneamente con
    una calificación mínima y un año de lanzamiento límite.
    """
    contador = 0
    
    for fila in catalogo:
        anio = fila[1]
        calificacion = fila[2]
        
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            
    return contador


def main():
    # Matriz con formato: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.5, "Drama"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.6, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Matrix", 1999, 8.7, "Acción"],
        ["Intensamente 2", 2024, 7.7, "Animación"]
    ]
    
    # Criterios establecidos para evaluar popularidad y actualidad
    umbral_calificacion = 8.0
    anio_limite = 2020
    
    # Llamado a la función de conteo
    total_cumplen = contar_titulos_filtrados(catalogo, umbral_calificacion, anio_limite)
    
    # Salida de resultados
    print("--- VIDEOTECA DIGITAL: REPORTE DE POPULARIDAD Y ACTUALIDAD ---")
    print(f"Criterios -> Calificación >= {umbral_calificacion} | Año >= {anio_limite}")
    print(f"Total de títulos que cumplen con ambos criterios: {total_cumplen}")


if __name__ == "__main__":
    main()