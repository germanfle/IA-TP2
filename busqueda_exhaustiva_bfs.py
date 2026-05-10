# ================================================================================
# TP2 – Búsqueda Exhaustiva (BFS) con Cola FIFO
# Problema: Posicionamiento del brazo robótico sobre el bloque de motor
# Materia: INF404 Inteligencia Artificial – Licenciatura en Informática - Siglo 21
# ================================================================================
from collections import deque
# DEFINICIÓN DEL PROBLEMA. Configuración del brazo robótico
INICIO, META = 0, 6
DELTA_H = 1
RANGO_FISICO = range(-15, 15 + 1)  # Límites del riel del brazo (de -15 a 15)
# OPERADORES. Movimientos posibles del brazo
def obtener_sucesores(pos):
    """Genera movimientos válidos dentro del límite del riel."""
    for mov in [pos - DELTA_H, pos + DELTA_H]:
        if mov in RANGO_FISICO:
            yield mov
# BFS – BÚSQUEDA EN ANCHURA (Cola FIFO)
def buscar_solucion(inicio, objetivo):
    # (posición, camino_recorrido)
    cola = deque([(inicio, [inicio])])
    visitados = {inicio}
    stats = {"explorados": 0, "max_cola": 1}

    print(f"\nIniciando BFS: {inicio} -> {objetivo}")
    print(f"{'Paso':<6} | {'Pos':<5} | {'Cola':<5} | Camino")
    print("-" * 50)

    while cola:
        stats["max_cola"] = max(stats["max_cola"], len(cola))
        actual, ruta = cola.popleft()
        stats["explorados"] += 1
        
        print(f"{stats['explorados']:<6} | {actual:<5} | {len(cola)+1:<5} | {ruta}")

        if actual == objetivo:
            stats["generados"] = stats["explorados"] + len(cola)
            return ruta, stats

        for vecino in obtener_sucesores(actual):
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append((vecino, ruta + [vecino]))

    return None, stats
# EJECUCIÓN Y PRESENTACIÓN DE RESULTADOS
if __name__ == "__main__":
    solucion, s = buscar_solucion(INICIO, META)
    
    if solucion:
        rendimiento = s["explorados"] / s["generados"]
        print("\n" + "="*40)
        print(f"ÉXITO: Objetivo alcanzado en {len(solucion)-1} pasos")
        print(f"Ruta: {solucion}")
        print(f"Nodos: {s['explorados']} explorados / {s['generados']} generados")
        print(f"Factor de eficiencia (P): {rendimiento:.3f}")
        print("="*40)
    else:
        print("\nNo se encontró una trayectoria válida.")