# Kley Bastos
# C.C: 1101261081
# Grupo: 213022_399
# Programa: Ingeniería de Sistemas - UNAD
# Código fuente: autoría propia
#
# Problema 5 - Fase 5 Evaluación Final POA
# Una matriz registra las horas trabajadas por un equipo durante la semana
# con el formato: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes].
# El programa calcula el total de horas semanales de cada persona y
# clasifica su jornada laboral.

# Umbral de horas semanales a partir del cual se considera sobretiempo
LIMITE_HORAS = 40


def calcular_jornada(fila):
    """
    Calcula el total de horas semanales de un recurso y clasifica su jornada.

    Args:
        fila (list): [nombre, lunes, martes, miercoles, jueves, viernes]

    Returns:
        tuple: (total_horas, clasificacion)
    """
    total_horas = 0
    for horas_dia in fila[1:]:  # se omite la posición 0, que es el nombre
        total_horas += horas_dia

    if total_horas > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def main():
    """Crea la matriz del equipo y muestra el reporte de horas semanales."""
    # Matriz de 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Andrea Gómez", 8, 8, 8, 8, 8],
        ["Carlos Ruiz", 9, 10, 9, 8, 10],
        ["Lucía Pérez", 7, 8, 6, 8, 7],
        ["Miguel Torres", 10, 9, 8, 9, 7],
    ]

    print("=== REPORTE SEMANAL DE HORAS TRABAJADAS ===")
    print(f"{'Recurso':<16}{'Total horas':>12}   Clasificación")
    print("-" * 48)

    for fila in matriz_horas:
        nombre = fila[0]
        total_horas, clasificacion = calcular_jornada(fila)
        print(f"{nombre:<16}{total_horas:>12}   {clasificacion}")


if __name__ == "__main":
    main()
