import pgzrun
import random

message= ""
score=0



#title of the game window
TITLE="Shoot the alien"
WIDTH=500  #width of the window
HEIGHT=500  #heigh of the window

#loading the image
alien=Actor("alien.png")
def draw():
    screen.clear()
    screen.fill("Black")
    alien.draw()
    screen.draw.text(message,(250,250),color="pink",fontsize=30)

#changing the position
def placealien():
    alien.x=random.randint(30,450)
    alien.y=random.randint(30,450)

def on_mouse_down(pos):
    global message
    global score
    if alien.collidepoint(pos):    #checks collision between mouse and alien image
        message="good shot!"
        score=score+1
        print("Your score is " , score)
        placealien()
        
    else:
        message="you missed :("
        score=score-1
        print("Your score is" , score)

  


placealien()
pgzrun.go()