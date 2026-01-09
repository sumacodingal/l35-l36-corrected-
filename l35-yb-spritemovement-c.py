import pygame
def main():
    pygame.init()
    screenwidth, screenheight = 500, 300
    screen = pygame.display.set_mode((screenwidth, screenheight))
    pygame.display.set_caption("COLOUR CHANGING SPRITE")
    colors = {"red" : pygame.Color("red"),
               "yellow" : pygame.Color("yellow"), 
               "blue" : pygame.Color("blue"), 
               "green" : pygame.Color("green"), 
               "white" : pygame.Color("white")}
    currentcolor = colors["white"]
    x, y = 30, 30
    spritewidth, spriteheight = 60, 70
    speed = 10
    clock = pygame.time.Clock()
    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        
        pressed = pygame.key.get_pressed()
        
        if pressed[pygame.K_LEFT]:
            x -= speed
        elif pressed[pygame.K_RIGHT]:
            x += speed
        elif pressed[pygame.K_UP]:
            y -= speed
        elif pressed[pygame.K_DOWN]:
            y += speed
        
        # Keep within boundaries
        x = max(0, min(x, screenwidth - spritewidth))
        y = max(0, min(y, screenheight - spriteheight))
        
        if x == 0:
            currentcolor = colors["yellow"]
        elif x == screenwidth - spritewidth:
            currentcolor = colors["blue"]
        elif y == 0:
            currentcolor = colors["green"]
        elif y == screenheight - spriteheight:
            currentcolor = colors["red"]
        else:
            currentcolor = colors["white"]
        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, currentcolor, (x, y, spritewidth, spriteheight))
        pygame.display.flip()
        clock.tick(90)
    pygame.quit()
if __name__ == "__main__":
    main()