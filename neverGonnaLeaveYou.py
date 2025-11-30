#messing around
import pygame 
import ctypes

#widnow
w = 512
h = 512

window = pygame.display.set_mode((w, h))

#loopy loop
while True:
    for event in pygame.event.get():#looks for event
        if event.type == pygame.QUIT:#check if event is quit
            ctypes.windll.user32.MessageBoxW(0, "you aint leaving", "NOPE", 0x30)#pop up box 