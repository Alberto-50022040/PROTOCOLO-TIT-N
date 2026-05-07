import numpy as np
import pandas as pd

NF = 6
RBWs = [100e3, 10e3, 1e3]

def noise_floor(RBW, NF):
    return -174 + 10*np.log10(RBW) + NF

def analizar_ruido():

    print("\n--- CERTIFICACIÓN Y RBW ---")

    resultados = []

    for rbw in RBWs:

        ruido = noise_floor(rbw, NF)

        resultados.append({
            "RBW (Hz)": rbw,
            "Ruido (dBm)": round(ruido, 2)
        })

    df = pd.DataFrame(resultados)

    print(df.to_string(index=False))