import pgzrun
from random import randint

TITLE = "ALIEN GAME"
WIDTH, HEIGHT = 500, 500

msg = ""

# creating the character
alien = Actor("alien")


def draw():
    screen.clear()
    screen.fill("#590d22")
    alien.draw()
    screen.draw.text(msg, center=(400, 20), fontsize=30, color="white")


def update():
    pass


def place_alien():
    alien.x = randint(50, 450)
    alien.y = randint(50, 450)


def on_mouse_down(pos):
    global msg
    if alien.collidepoint(pos):
        msg = "Good Shot:)"
        place_alien()
    else:
        msg = "You Missed :("


place_alien()
pgzrun.go()
