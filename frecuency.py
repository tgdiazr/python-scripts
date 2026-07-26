import turtle
import colorsys
import pygame
import numpy as np

# --- Configuración de audio ---
SAMPLE_RATE = 44100
pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=1, buffer=512)

def generar_tono(frecuencia, tipo_onda, duracion=0.04, volumen=0.3):
    frames = int(SAMPLE_RATE * duracion)
    t = np.linspace(0, duracion, frames, endpoint=False)

    if tipo_onda == "senoidal":
        onda = np.sin(2 * np.pi * frecuencia * t)
    elif tipo_onda == "cuadrada":
        onda = np.sign(np.sin(2 * np.pi * frecuencia * t))
    elif tipo_onda == "sierra":
        onda = 2 * (t * frecuencia % 1) - 1
    elif tipo_onda == "triangular":
        onda = 2 * np.abs(2 * (t * frecuencia % 1) - 1) - 1

    onda = (onda * volumen * 32767).astype(np.int16)
    pygame.sndarray.make_sound(onda).play()

def frecuencia_base_por_lados(lados):
    mapa = {3: 130.81, 4: 196.00, 5: 261.63, 6: 329.63, 8: 392.00, 12: 523.25}
    return mapa.get(lados, 440.00)

# --- Preguntas al usuario ---
print("\n=== CONFIGURACIÓN DE SONIDO ===")
print("Tipos de onda disponibles:")
print("  1. Senoidal   → suave y pura")
print("  2. Cuadrada   → electrónica / retro")
print("  3. Sierra     → áspera / sintetizador")
print("  4. Triangular → entre senoidal y cuadrada")

opciones = {"1": "senoidal", "2": "cuadrada", "3": "sierra", "4": "triangular"}
eleccion = input("Elige el tipo de onda (1-4) [1]: ").strip() or "1"
tipo_onda = opciones.get(eleccion, "senoidal")

volumen = float(input("Volumen (0.0 a 1.0) [0.3]: ") or 0.3)
volumen = max(0.0, min(1.0, volumen))  # clamp por seguridad

print("\n=== CONFIGURACIÓN DE ESPIRAL ===")
lados    = int(input("Número de lados [4]: ") or 4)
vueltas  = int(input("Número de vueltas [10]: ") or 10)
longitud = float(input("Longitud inicial [5]: ") or 5)
paso     = float(input("Paso de crecimiento [2]: ") or 2)

# --- Frecuencia según lados ---
freq_base = frecuencia_base_por_lados(lados)
freq_max  = freq_base * 3

print(f"\n✓ Onda: {tipo_onda} | Nota base: {freq_base}Hz | Lados: {lados}")

# --- Turtle setup ---
screen = turtle.Screen()
screen.bgcolor("black")
screen.title(f"Espiral {tipo_onda}")
t = turtle.Turtle()
t.speed(6)
t.width(2)
t.hideturtle()

angulo        = 360 / lados
pasos_totales = lados * vueltas

# --- Dibujar con sonido ---
for i in range(pasos_totales):
    hue = i / pasos_totales
    r, g, b = colorsys.hsv_to_rgb(hue, 1, 1)
    t.pencolor(r, g, b)

    progreso   = i / pasos_totales
    frecuencia = freq_base + (freq_max - freq_base) * progreso
    generar_tono(frecuencia, tipo_onda, volumen=volumen)

    t.forward(longitud)
    t.right(angulo)
    longitud += paso

pygame.time.wait(500)
turtle.done()