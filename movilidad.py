import numpy as np
import pandas as pd

c = 3e8
fc = 900e6
timeslot_gsm = 577e-6

velocidades_kmh = [50, 250]

def kmh_to_ms(v_kmh):
    return v_kmh / 3.6

def doppler_shift(v_ms, fc, c=3e8):
    return (v_ms * fc) / c

def coherence_time(fd):
    return 0.423 / fd

def analizar_movilidad():

    print("\n--- ESCENARIO A: MOVILIDAD ---")

    resultados = []

    for v_kmh in velocidades_kmh:

        v_ms = kmh_to_ms(v_kmh)
        fd = doppler_shift(v_ms, fc)
        Tc = coherence_time(fd)

        estable = Tc > timeslot_gsm

        resultados.append({
            "Velocidad (km/h)": v_kmh,
            "Velocidad (m/s)": round(v_ms, 2),
            "Doppler (Hz)": round(fd, 2),
            "Tiempo coherencia (ms)": round(Tc * 1e3, 3),
            "Canal estable": estable
        })

    df = pd.DataFrame(resultados)

    print(df.to_string(index=False))