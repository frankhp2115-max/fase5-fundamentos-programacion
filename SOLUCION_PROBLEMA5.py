"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (código 213022)
Problema 5: cálculo de horas semanales y clasificación de jornada.
 
Matriz: [Nombre del recurso, lunes, martes, miércoles, jueves, viernes]
Regla: total > 40 -> "Sobretiempo"; en caso contrario -> "Horario estándar".
"""
 
recursos = [
    ["Ana", 8, 8, 8, 8, 10],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura", 7, 8, 8, 7, 8],
    ["Andrés", 9, 9, 9, 9, 9]
]
 
 
def calcular_y_clasificar(horas):
    """Suma las horas de lunes a viernes y clasifica la jornada."""
    total = sum(horas)
 
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
 
    return total, clasificacion
 
 
def mostrar_informe(matriz):
    """Recorre la matriz y presenta el total y la clasificación."""
    print("\nINFORME DE HORAS TRABAJADAS - LUNES A VIERNES")
    print("-" * 62)
    print(f'{"Recurso":<15}{"Total de horas":<18}Clasificación')
    print("-" * 62)
 
    for recurso in matriz:
        nombre = recurso[0]
        horas = recurso[1:]
        total, clasificacion = calcular_y_clasificar(horas)
        print(f"{nombre:<15}{total:<18}{clasificacion}")
 
    print("-" * 62)
 
 
if __name__ == "__main__":
    mostrar_informe(recursos)
