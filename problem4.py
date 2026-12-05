# Función que evalúa si un título cumple ambos criterios
def cumple_criterios(anio, calificacion, umbral_calificacion, anio_limite):
    if calificacion >= umbral_calificacion and anio >= anio_limite:
        return True
    else:
        return False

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

# Inicializamos el contador en cero
contador = 0

# Recorremos cada fila de la matriz y llamamos a la función en cada vuelta
for fila in catalogo:
    anio = fila[1]
    calificacion = fila[2]
    
    if cumple_criterios(anio, calificacion, umbral_calificacion, anio_limite):
        contador = contador + 1

# Mostramos el resultado final en pantalla
print("--- VIDEOTECA DIGITAL: REPORTE DE POPULARIDAD Y ACTUALIDAD ---")
print("Criterios -> Calificación >=", umbral_calificacion, "| Año >=", anio_limite)
print("Total de títulos que cumplen con ambos criterios:", contador)