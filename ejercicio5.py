# 1. MATRIZ: Nombre del Recurso, horas Lunes a Viernes
horas_equipo = [
    ["Ana Torres",    8, 9, 8, 8, 9],
    ["Luis Gómez",    8, 8, 8, 8, 8],
    ["Carla Ruiz",    9, 9, 9, 9, 9],
    ["Pedro Salas",   7, 8, 7, 6, 8],
]

UMBRAL_HORAS = 40

# 2. MÓDULO: calcula el total y clasifica la jornada
def calcular_jornada(recurso):
    nombre = recurso[0]
    horas_dias = recurso[1:]         
    total_horas = sum(horas_dias)

    if total_horas > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total_horas, clasificacion


# 3. SALIDA: procesar cada recurso e imprimir resultados
def generar_reporte(matriz):
    print(f"{'Recurso':<15}{'Total Horas':<15}{'Clasificación'}")
    print("-" * 45)
    for recurso in matriz:
        nombre, total, clasificacion = calcular_jornada(recurso)
        print(f"{nombre:<15}{total:<15}{clasificacion}")


generar_reporte(horas_equipo)