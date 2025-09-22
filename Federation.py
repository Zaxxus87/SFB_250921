import pygame
from pygame.locals import *

class Federation:

        def __init__(self):
                self.image = []
                self.image.append(pygame.image.load('Federation1.jpg'))
                self.image.append(pygame.image.load('Federation2.jpg'))
                self.image.append(pygame.image.load('Federation3.jpg'))
                self.image.append(pygame.image.load('Federation4.jpg'))
                self.image.append(pygame.image.load('Federation5.jpg'))
                self.image.append(pygame.image.load('Federation6.jpg'))

        def getImageList(self):
                return self.image
