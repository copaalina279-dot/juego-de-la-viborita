import turtle
import time
import random

# Variables para llevar el control del juego
puntuacion = 0
record_alto = 0
retraso = 0.1 # Esta variable controla la velocidad (menos tiempo = más rápido)
manzanas_comidas = 0

# 1. Configuración de la ventana del juego
ventana = turtle.Screen()
ventana.title("Juego de la Viborita con Extensiones")
ventana.bgcolor("black")
ventana.setup(width=600, height=600)
ventana.tracer(0) 

# 2. Cabeza de la serpiente
cabeza = turtle.Turtle()
cabeza.speed(0)
cabeza.shape("square")
cabeza.color("cyan") 
cabeza.penup()
cabeza.goto(0, 0)
cabeza.direction = "stop"

# 3. Comida de la serpiente
comida = turtle.Turtle()
comida.speed(0)
comida.shape("circle")
comida.color("yellow") 
comida.penup()
comida.goto(0, 100)

# 4. Texto del marcador (Puntuación y Velocidad)
marcador = turtle.Turtle()
marcador.speed(0)
marcador.color("white")
marcador.penup()
marcador.hideturtle() 
marcador.goto(0, 260)
marcador.write("Puntos: 0   Récord: 0   Nivel: 1", align="center", font=("Courier", 16, "normal"))

# 5. Cuerpo de la serpiente
cuerpo = []

# 6. Funciones para cambiar de dirección
def ir_arriba():
    if cabeza.direction != "down":
        cabeza.direction = "up"

def ir_abajo():
    if cabeza.direction != "up":
        cabeza.direction = "down"

def ir_izquierda():
    if cabeza.direction != "right":
        cabeza.direction = "left"

def ir_derecha():
    if cabeza.direction != "left":
        cabeza.direction = "right"

# 7. Función del movimiento de la cabeza
def mover():
    if cabeza.direction == "up":
        y = cabeza.ycor()
        cabeza.sety(y + 20)

    if cabeza.direction == "down":
        y = cabeza.ycor()
        cabeza.sety(y - 20)

    if cabeza.direction == "left":
        x = cabeza.xcor()
        cabeza.setx(x - 20)

    if cabeza.direction == "right":
        x = cabeza.xcor()
        cabeza.setx(x + 20)

# 8. Escuchar el teclado
ventana.listen()
ventana.onkeypress(ir_arriba, "Up")
ventana.onkeypress(ir_abajo, "Down")
ventana.onkeypress(ir_izquierda, "Left")
ventana.onkeypress(ir_derecha, "Right")

# 9. Bucle principal del juego
while True:
    ventana.update()

    # ¿Chocó con las paredes? (Reiniciar juego)
    if cabeza.xcor() > 280 or cabeza.xcor() < -280 or cabeza.ycor() > 280 or cabeza.ycor() < -280:
        time.sleep(1)
        cabeza.goto(0, 0)
        cabeza.direction = "stop"
        
        # Esconder el cuerpo viejo
        for segmento in cuerpo:
            segmento.goto(1000, 1000)
        cuerpo.clear()
        
        # Resetear variables de dificultad
        puntuacion = 0
        retraso = 0.1
        manzanas_comidas = 0
        
        marcador.clear()
        marcador.write(f"Puntos: {puntuacion}   Récord: {record_alto}   Nivel: 1", align="center", font=("Courier", 16, "normal"))

    # ¿Comió la manzana?
    if cabeza.distance(comida) < 20:
        # Extensión: Efecto visual de destello (cambia a gris oscuro un instante)
        ventana.bgcolor("#1a1a1a")
        
        # Mover comida a un lugar aleatorio
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        comida.goto(x, y)

        # Crecer el cuerpo
        nuevo_segmento = turtle.Turtle()
        nuevo_segmento.speed(0)
        nuevo_segmento.shape("square")
        nuevo_segmento.color("deep sky blue") 
        nuevo_segmento.penup()
        cuerpo.append(nuevo_segmento)
        
        # Aumentar puntos
        puntuacion += 10
        manzanas_comidas += 1
        
        # Extensión: Aumentar velocidad cada 3 manzanas
        if manzanas_comidas % 3 == 0:
            if retraso > 0.03: # Ponemos un límite para que no sea imposible de jugar
                retraso -= 0.015 
        
        if puntuacion > record_alto:
            record_alto = puntuacion
            
        # Calcular el nivel actual para mostrarlo
        nivel_actual = (manzanas_comidas // 3) + 1
        marcador.clear()
        marcador.write(f"Puntos: {puntuacion}   Récord: {record_alto}   Nivel: {nivel_actual}", align="center", font=("Courier", 16, "normal"))
        
        # Volver al fondo negro original
        ventana.bgcolor("black")

    # Mover el cuerpo de la serpiente
    total_segmentos = len(cuerpo)
    for i in range(total_segmentos - 1, 0, -1):
        x = cuerpo[i-1].xcor()
        y = cuerpo[i-1].ycor()
        cuerpo[i].goto(x, y)

    if total_segmentos > 0:
        x = cabeza.xcor()
        y = cabeza.ycor()
        cuerpo[0].goto(x, y)

    mover()

    # ¿Se molió la cola? (Reiniciar juego)
    for segmento in cuerpo:
        if segmento.distance(cabeza) < 20:
            time.sleep(1)
            cabeza.goto(0, 0)
            cabeza.direction = "stop"
            
            for seg in cuerpo:
                seg.goto(1000, 1000)
            cuerpo.clear()
            
            puntuacion = 0
            retraso = 0.1
            manzanas_comidas = 0
            
            marcador.clear()
            marcador.write(f"Puntos: {puntuacion}   Récord: {record_alto}   Nivel: 1", align="center", font=("Courier", 16, "normal"))

    # Extensión: Aquí usamos la variable dinámica para controlar los fotogramas
    time.sleep(retraso)

ventana.mainloop()