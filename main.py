import pygame
from constants import *
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED
from logger import log_state
from player import Player


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers =(updatable, drawable)

    player = Player(SCREEN_WIDTH /2, SCREEN_HEIGHT /2)

    clock = pygame.time.Clock()
    dt = 0

    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        #player.draw(screen)
        for draw in drawable:
            draw.draw(screen)
        pygame.display.flip()
        #player.update(dt)
        updatable.update(dt)
        dt = clock.tick(60) / 1000
       
    
    

    
        

if __name__ == "__main__":
    main()

