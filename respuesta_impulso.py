
import numpy as np
import matplotlib.pyplot as plt
import soundfile as sf
from pathlib import Path


# --------------------------------------------------
# 1. CONFIGURACIÓN DE RUTAS
# --------------------------------------------------

# Obtener la carpeta principal del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Definir carpetas de destino
graficos_dir = BASE_DIR / "graficos"
audio_dir = BASE_DIR / "audio"

# Crear las carpetas si no existen
graficos_dir.mkdir(exist_ok=True)
audio_dir.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. GENERACIÓN DE LA RESPUESTA AL IMPULSO
# --------------------------------------------------

# Frecuencia de muestreo
fs = 44100

# Duración de la respuesta al impulso
duracion = 2.0

# Cantidad total de muestras
cantidad_muestras = int(fs * duracion)

# Crear una señal inicialmente vacía
ir = np.zeros(cantidad_muestras)

# Impulso inicial
ir[0] = 1.0

# Primeras reflexiones
ir[int(0.08 * fs)] = 0.5
ir[int(0.17 * fs)] = 0.3
ir[int(0.31 * fs)] = 0.2


# --------------------------------------------------
# 3. GENERACIÓN DE LA COLA REVERBERANTE
# --------------------------------------------------

# Generador de números aleatorios
rng = np.random.default_rng(42)

# Crear eje temporal
tiempo = np.arange(cantidad_muestras) / fs

# Generar ruido aleatorio
ruido = rng.normal(size=cantidad_muestras)

# Crear una envolvente de decaimiento exponencial
decaimiento = np.exp(-tiempo / 0.35)

# Construir la cola reverberante
cola = 0.04 * ruido * decaimiento

# Incorporar la cola a partir de los 0.4 segundos
inicio_cola = int(0.4 * fs)

ir[inicio_cola:] += cola[inicio_cola:]


# --------------------------------------------------
# 4. PREPARACIÓN DE LOS IMPULSOS PARA EL GRÁFICO
# --------------------------------------------------

# Posiciones temporales de los impulsos
tiempos_impulsos = [0, 0.08, 0.17, 0.31]

# Amplitudes de los impulsos
amplitudes_impulsos = [1.0, 0.5, 0.3, 0.2]


# --------------------------------------------------
# 5. VISUALIZACIÓN DE LA RESPUESTA AL IMPULSO
# --------------------------------------------------

# Crear figura con dos gráficos
fig, ax = plt.subplots(2, 1, figsize=(11, 7))


# GRÁFICO 1: RESPUESTA COMPLETA

# Representar el impulso inicial y las primeras reflexiones
ax[0].vlines(
    tiempos_impulsos,
    0,
    amplitudes_impulsos,
    color="C0"
)

# Representar la cola reverberante
ax[0].plot(
    tiempo[inicio_cola:],
    ir[inicio_cola:],
    linewidth=0.7
)

ax[0].set_title("Respuesta al impulso - Vista completa")
ax[0].set_xlabel("Tiempo (segundos)")
ax[0].set_ylabel("Amplitud")
ax[0].grid()


# GRÁFICO 2: DETALLE DE LA COLA REVERBERANTE

# Representar las muestras de la cola
ax[1].plot(
    tiempo[inicio_cola:],
    ir[inicio_cola:],
    linewidth=0.7
)

ax[1].set_xlim(0.4, 1.5)
ax[1].set_title("Detalle de la cola reverberante")
ax[1].set_xlabel("Tiempo (segundos)")
ax[1].set_ylabel("Amplitud")
ax[1].grid()


# Ajustar distribución de los gráficos
plt.tight_layout()


# --------------------------------------------------
# 6. GUARDADO DEL GRÁFICO
# --------------------------------------------------

plt.savefig(
    graficos_dir / "respuesta_impulso.png",
    dpi=300
)

# Mostrar gráfico
plt.show()


# --------------------------------------------------
# 7. EXPORTACIÓN DEL ARCHIVO DE AUDIO
# --------------------------------------------------

sf.write(
    audio_dir / "respuesta_impulso.wav",
    ir,
    fs
)

print("Experimento finalizado correctamente.")
print("Gráfico guardado en:", graficos_dir)
print("Audio guardado en:", audio_dir)
