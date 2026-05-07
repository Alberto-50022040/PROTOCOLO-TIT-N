from movilidad import analizar_movilidad
from espectro import planificacion_espectral
from ruido import analizar_ruido

if __name__ == "__main__":

    print("\n==============================")
    print("PROTOCOLO TITÁN - GSM/EDGE")
    print("==============================")

    analizar_movilidad()

    planificacion_espectral()

    analizar_ruido()