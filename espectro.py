import numpy as np

arfcn_total = 24
N_cluster = 4
radio_celda = 1.5e3

def reuse_distance(R, N):
    return R * np.sqrt(3 * N)

def planificacion_espectral():

    print("\n--- ESCENARIO B: PLANIFICACIÓN ESPECTRAL ---")

    portadoras_por_celda = arfcn_total // N_cluster

    print(f"Portadoras por celda: {portadoras_por_celda}")

    ARFCNs = np.arange(1, arfcn_total + 1)

    cluster = {
        "Celda A": ARFCNs[0:6],
        "Celda B": ARFCNs[6:12],
        "Celda C": ARFCNs[12:18],
        "Celda D": ARFCNs[18:24]
    }

    for celda, canales in cluster.items():
        print(f"{celda}: {canales}")

    D = reuse_distance(radio_celda, N_cluster)

    print(f"Distancia de reutilización: {D/1000:.2f} km")