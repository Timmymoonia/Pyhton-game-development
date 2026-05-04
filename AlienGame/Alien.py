import pgzrun
import random


WIDTH= 650
HEIGHT= 650

alien = Actor("alien")
alien.x=random.randint(45,WIDTH-45)
alien.y=random.randint(45, HEIGHT-45) 



def draw():
    screen.fill('Navy')
    alien.draw()


def on_mouse_down(pos):
    if alien.collidepoint(pos):
        alien.x=random.randint(45,WIDTH-45)
        alien.y=random.randint(45, HEIGHT-45)



pgzrun.go()