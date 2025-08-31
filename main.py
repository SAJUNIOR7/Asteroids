import pygame
from constants import *

def main():
    pygame.init()  # Added parentheses
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    while True:  # Changed 'true' to 'True'
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill((0, 0, 0))  # Fixed the fill method call
        pygame.display.flip()   # Added display.flip() to update the screen

if __name__ == "__main__":
    main()
