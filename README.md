# Generador de respuesta al impulso (IR)

Este proyecto contiene un único script, `respuesta_impulso.py`, que genera una **respuesta al impulso (IR, por sus siglas en inglés *Impulse Response*)** sintética: una señal que representa cómo responde un espacio acústico a un sonido breve (por ejemplo, un chasquido o un disparo de pistola de arranque). Se usa típicamente para simular reverberación en mezclas de audio o plugins de convolución.

El script:

1. Crea un impulso directo y tres primeras reflexiones.
2. Añade una cola reverberante de ruido con decaimiento exponencial.
3. Genera dos gráficos (vista completa y detalle de la cola) y los guarda como PNG.
4. Exporta la señal como archivo de audio WAV.

No necesita descargar archivos de audio ni datos externos: todo se genera de forma determinista (misma semilla aleatoria → mismo resultado).

---

## Cómo funciona

El código está organizado en 7 bloques:

| Bloque | Qué hace |
| --- | --- |
| 1. Configuración de rutas | Calcula `BASE_DIR` (carpeta padre del proyecto) y crea las carpetas `graficos/` y `audio/` si no existen. |
| 2. Generación de la IR | Crea un arreglo de ceros con `fs = 44100` Hz y `duracion = 2.0` s (88 200 muestras). Coloca el impulso directo en `t = 0` con amplitud `1.0` y reflexiones en 0.08 s (0.5), 0.17 s (0.3) y 0.31 s (0.2). |
| 3. Cola reverberante | Genera ruido gaussiano con `np.random.default_rng(42)`, lo multiplica por una envolvente `exp(-t / 0.35)` y lo añade a partir de los 0.4 s con ganancia 0.04. |
| 4. Datos para el gráfico | Define las posiciones y amplitudes de los impulsos que se dibujarán. |
| 5. Visualización | Crea una figura de 2 subgráficos: IR completa y zoom de la cola entre 0.4 y 1.5 s. |
| 6. Guardado del gráfico | Guarda `respuesta_impulso.png` a 300 dpi y muestra la ventana con `plt.show()`. |
| 7. Exportación de audio | Escribe `respuesta_impulso.wav` a 44.1 kHz con `soundfile`. |

### Parámetros que puedes cambiar

- `fs`: frecuencia de muestreo (44100 por defecto; 48000 también es habitual).
- `duracion`: duración total de la IR en segundos.
- `ir[int(0.08 * fs)] = 0.5`, etc.: tiempo y amplitud de cada reflexión temprana.
- `0.35` en `np.exp(-tiempo / 0.35)`: constante de decaimiento de la cola (relacionada con el RT60 del espacio simulado).
- `42` en `default_rng(42)`: semilla aleatoria; cámbiala para obtener otra cola.
- `0.04`: nivel de la cola respecto al impulso directo.

---

## Requisitos

- **Python 3.8 o superior** (se recomienda 3.10+).
- Dependencias (se instalan con `pip`):
  - `numpy >= 1.17` (necesario para `default_rng`)
  - `matplotlib`
  - `soundfile` (en Windows y macOS incluye `libsndfile`; en Linux puede hacer falta el paquete del sistema, ver más abajo)

Opcional: un entorno virtual (`venv`, incluido en Python) para aislar las dependencias. Es la forma recomendada.

---

## Instalación

### Windows

1. Instala Python desde [python.org](https://www.python.org/downloads/windows/) (marca **Add Python to PATH**) o con:
   ```powershell
   winget install Python.Python.3.12
   ```
2. Abre **PowerShell** en la carpeta del proyecto (`ir_generator`):
   ```powershell
   cd $env:USERPROFILE\Desktop\ir_generator
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   Si PowerShell bloquea la activación, ejecuta antes:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   ```
   (Alternativa con CMD: `.venv\Scripts\activate.bat`.)
3. Instala las dependencias:
   ```powershell
   pip install numpy matplotlib soundfile
   ```

### macOS

1. Instala Python con Homebrew (recomendado) o desde [python.org](https://www.python.org/downloads/macos/):
   ```bash
   brew install python
   ```
   Comprueba con `python3 --version`.
2. En la carpeta del proyecto:
   ```bash
   cd ~/Desktop/ir_generator
   python3 -m venv .venv
   source .venv/bin/activate
   pip install numpy matplotlib soundfile
   ```

### Linux

Instala Python, pip y la biblioteca de audio del sistema. Según tu distribución:

**Debian / Ubuntu / Linux Mint:**
```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip libsndfile1
```

**Fedora / RHEL:**
```bash
sudo dnf install python3 python3-pip libsndfile
```

**Arch / Manjaro:**
```bash
sudo pacman -S python python-pip libsndfile
```

Luego, en la carpeta del proyecto:

```bash
cd ~/Desktop/ir_generator
python3 -m venv .venv
source .venv/bin/activate
pip install numpy matplotlib soundfile
```

> En Debian/Ubuntu, si `pip` se queja de "externally-managed-environment", el entorno virtual (`venv`) evita el problema. Si además aparece un error relacionado con `libsndfile`, instala `libsndfile1-dev` y vuelve a ejecutar `pip install soundfile`.

---

## Uso

Con el entorno virtual activado, ejecuta:

```bash
python respuesta_impulso.py
```

En macOS/Linux, si `python` no existe, usa `python3`:

```bash
python3 respuesta_impulso.py
```

Al terminar verás en la terminal:

```
Experimento finalizado correctamente.
Gráfico guardado en: ...
Audio guardado en: ...
```

Se abrirá una ventana con los gráficos. Ciérrala para que el script termine del todo (en algunos entornos `plt.show()` bloquea hasta cerrar la ventana).

### Archivos generados

El script calcula las rutas con:

```python
BASE_DIR = Path(__file__).resolve().parent.parent
```

Es decir, **las carpetas de salida se crean un nivel por encima de la carpeta del script**. Si el archivo está en `.../Desktop/ir_generator/respuesta_impulso.py`, los resultados quedan en:

```
.../Desktop/
├── ir_generator/
│   └── respuesta_impulso.py
├── graficos/
│   └── respuesta_impulso.png   # 300 dpi
└── audio/
    └── respuesta_impulso.wav   # 44.1 kHz, 2 s, mono
```

Si prefieres que los archivos se guarden dentro de la propia carpeta `ir_generator`, cambia esa línea por:

```python
BASE_DIR = Path(__file__).resolve().parent
```

### Ejecutar sin ventana gráfica (servidores / SSH)

En Linux sin escritorio, matplotlib puede usar un backend interactivo que falle. Para guardar solo el PNG:

```bash
MPLBACKEND=Agg python3 respuesta_impulso.py
```

O en Windows PowerShell:

```powershell
$env:MPLBACKEND = "Agg"; python respuesta_impulso.py
```

---

## Solución de problemas

| Problema | Solución |
| --- | --- |
| `ModuleNotFoundError: No module named 'numpy'` (o matplotlib / soundfile) | Activa el entorno virtual y vuelve a ejecutar `pip install numpy matplotlib soundfile`. |
| `python: command not found` | Usa `python3` (macOS/Linux) o reinstala Python marcando *Add Python to PATH* en Windows. |
| Error de `libsndfile` al importar `soundfile` | Linux: `sudo apt install libsndfile1` (o `libsndfile` en Fedora/Arch). Windows/macOS: reinstala con `pip install --force-reinstall soundfile`. |
| La ventana de gráficos no aparece | Comprueba que no estás por SSH sin reenvío gráfico; usa `MPLBACKEND=Agg` para guardar el PNG igualmente. |
| No se encuentra la carpeta `graficos`/`audio` | Revisa el valor de `BASE_DIR`: apunta al **padre** de `ir_generator`, no al interior. |
| `AttributeError: 'default_rng'` | Actualiza NumPy: `pip install --upgrade numpy` (necesita >= 1.17). |

---

## Licencia

Uso libre para fines educativos y experimentación acústica.
