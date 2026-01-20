import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT

from logger import log_state

def main():
    print("Starting main")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    log_state()
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print("Got QUIT event, returning")
            return

    screen.fill("black")
    pygame.display.flip()

    print("Starting Asteroids with pygame version: 2.6.1")
    print("Screen width: 1280")
    print("Screen height: 720")


if __name__ == "__main__":
    main()
