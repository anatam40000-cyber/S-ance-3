import turtle
import colorsys

# Configuration de la fenêtre
t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor('black')
t.speed(0)

# Création de la spirale
n = 36  # Nombre de segments
for i in range(200):
    # Génère une couleur vive via l'espace colorimétrique HSV
    color = colorsys.hsv_to_rgb(i/n, 1.0, 1.0)
    t.pencolor(color)
    
    # Dessine et tourne
    t.forward(i * 2)
    t.left(59)  # L'angle crée l'effet de motif complexe

turtle.done()