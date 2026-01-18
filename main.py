from pygame import *

window = display.set_mode((800,800))
display.set_caption('Ping Pong')
fps = time.Clock()
background = transform.scale(image.load("images (7).jpg"),(800,800))




class GameSprite(sprite.Sprite):
    def __init__ (self,img,x,y,w,h,speed):
        super().__init__()
        self.image = transform.scale(image.load(img),(w,h))
        self.x = x
        self.y = y
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.direction = "right"
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))



class Player1 (GameSprite):
    def update(self):
        key_pressed = key.get_pressed()
        if key_pressed[K_UP] and self.rect.y < (700-75):
            self.rect.x += self.speed
        if key_pressed[K_DOWN] and self.rect.y > 5 :
            self.rect.x -= self.speed

class Player2(GameSprite):
    def update(self):
        key_pressed = key.get_pressed()
        if key_pressed[K_RIGHT] and self.rect.x < (700-75):
            self.rect.x += self.speed
        if key_pressed[K_LEFT] and self.rect.x > 5 :
            self.rect.x -= self.speed





p1 = Player1("wew.png",50,335,130,130,10)
p2 = Player2("wew.png",650,335,130,130,10)
    


game = True
while game is True:
    for e in event.get():
        if e.type == QUIT:
            game = False
        window.blit(background,(0,0))

        p1.reset()
        p1.update()
        p2.reset()
        p2.update()
        
        fps.tick(60)
        display.update()