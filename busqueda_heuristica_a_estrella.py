# ================================================================================
# TP2 – Búsqueda Heurística (A*) con Cola de Prioridad
# Problema: Posicionamiento del brazo robótico sobre el bloque de motor
# Materia: INF404 Inteligencia Artificial – Licenciatura en Informática - Siglo 21
# ================================================================================
import heapq
import math
# DEFINICIÓN DEL PROBLEMA. Configuración del brazo robótico
INICIO, META = 0, 6
DELTA_H = 1
LIMITES = range(-15, 15 + 1) # Límites del riel del brazo (de -15 a 15)
# SENSOR DE RELIEVE SUPERFICIAL
def leer_relieve(pos):
    """Simula la respuesta del sensor de proximidad (Gaussiana)."""
    sigma = 2.5
    return math.exp(-((pos - META)**2) / (2 * sigma**2))
# FUNCIÓN HEURÍSTICA h(n) — admisible
def heuristica(pos):
    """Cálculo de h(n): Manhattan ajustado por sensor de relieve."""
    return abs(pos - META) * (1.0 - leer_relieve(pos))
# A* – BÚSQUEDA HEURÍSTICA ÓPTIMA
def buscar_a_estrella(inicio, objetivo):
    # frontera: [(f, g, pos, ruta)]
    frontera = [(heuristica(inicio), 0, inicio, [inicio])]
    cerrada = set()
    stats = {"explorados": 0, "max_abierta": 1}

    print(f"\nBúsqueda A* (Heurística): {inicio} -> {objetivo}")
    print(f"{'Paso':<5} | {'Pos':<4} | {'g(n)':<5} | {'h(n)':<7} | {'f(n)':<7} | Ruta")
    print("-" * 65)

    while frontera:
        stats["max_abierta"] = max(stats["max_abierta"], len(frontera))
        f, g, pos, ruta = heapq.heappop(frontera)
        
        if pos in cerrada: continue
        
        stats["explorados"] += 1
        print(f"{stats['explorados']:<5} | {pos:<4} | {g:<5.1f} | {heuristica(pos):<7.3f} | {f:<7.3f} | {ruta}")

        if pos == objetivo:
            stats["generados"] = stats["explorados"] + len(frontera)
            return ruta, g, stats

        cerrada.add(pos)

        for paso in [-DELTA_H, DELTA_H]:
            vecino = pos + paso
            if vecino in LIMITES and vecino not in cerrada:
                g_nuevo = g + DELTA_H
                f_nuevo = g_nuevo + heuristica(vecino)
                heapq.heappush(frontera, (f_nuevo, g_nuevo, vecino, ruta + [vecino]))

    return None, 0, stats
# EJECUCIÓN Y PRESENTACIÓN DE RESULTADOS
if __name__ == "__main__":
    solucion, coste, s = buscar_a_estrella(INICIO, META)
    
    if solucion:
        rendimiento = s["explorados"] / s["generados"]
        print("\n" + "═"*50)
        print(f"OPTIMIZACIÓN ENCONTRADA")
        print(f"Ruta óptima: {solucion}")
        print(f"Pasos: {len(solucion)-1} | Coste g(n): {coste}")
        print(f"Explorados: {s['explorados']} | Eficiencia (P): {rendimiento:.3f}")
        print("═"*50)