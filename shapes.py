import pgzrun

WIDTH = 400
HEIGHT = 400

def draw():
    screen.fill('skyblue')
    rec=Rect(200, 200, 100, 50)
    screen.draw.rect(rec,'white')


pgzrun.go()