import pygame
from pygame import event

print('Setup Start')
pygame.init()
window = pygame.display.set_mode(size=(600, 480))
print('Setup End')

print('loop start')
while True:
    # check for all avents
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  # Close Windows
            quit()  # end pygame
