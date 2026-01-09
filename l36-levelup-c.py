import pygame
import random

screenwidth, screenheight = 500, 400
speed = 5  # Adjusted for per-frame movement
fontsize = 72

pygame.init()
bgimage = pygame.transform.scale(pygame.image.load("bg.jpg"), (screenwidth, screenheight))
font = pygame.font.SysFont("Times New Roman", fontsize)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(pygame.Color("dodgerblue"))
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()
    
    def move(self, xchange, ychange):
        self.rect.x = max(min(self.rect.x + xchange, screenwidth - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + ychange, screenheight - self.rect.height), 0)

screen = pygame.display.set_mode((screenwidth, screenheight))
pygame.display.set_caption("SPRITE COLLISION")
allsprites = pygame.sprite.Group()

sprite1 = Sprite(pygame.Color("navy"), 20, 30)
sprite1.rect.x = random.randint(0, screenwidth - sprite1.rect.width)
sprite1.rect.y = random.randint(0, screenheight - sprite1.rect.height)
allsprites.add(sprite1)

sprite2 = Sprite(pygame.Color("purple"), 20, 30)
sprite2.rect.x = random.randint(0, screenwidth - sprite2.rect.width)
sprite2.rect.y = random.randint(0, screenheight - sprite2.rect.height)
allsprites.add(sprite2)

running, won = True, False
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_x):
            running = False
    
    if not won:
        keys = pygame.key.get_pressed()
        xchange = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * speed
        ychange = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * speed
        sprite1.move(xchange, ychange)
        
        if sprite1.rect.colliderect(sprite2.rect):
            allsprites.remove(sprite2)
            won = True
    
    # Draw everything each frame
    screen.blit(bgimage, (0, 0))
    allsprites.draw(screen)
    
    if won:
        wintext = font.render("You Win!", True, pygame.Color("black"))
        screen.blit(wintext, ((screenwidth - wintext.get_width())//2, (screenheight - wintext.get_height())//2))
    
    pygame.display.flip()
    clock.tick(30)

pygame.quit()