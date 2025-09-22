import pygame
from pygame.locals import *

class PlayerOne:
        """
            This class represents a Faction
            Stores ship location and image that faces correct direction
        """
        def __init__(self, x, y, ship, index):
                self.x = x
                self.y = y
                self.index = index
                self.ship = ship
                self.shipList = ship.getImageList()

        def getX(self):
                return self.x

        def getY(self):
                return self.y

        def getShipImage(self):
                return self.shipList[self.index]

        def setIndex(self, index):
                self.index = index

        def move_normal(self):
                if self.index == 0:
                        self.y -= 51.962
                if self.index == 1:
                        self.x += 45
                        self.y -= 25.982
                if self.index == 2:
                        self.x += 45
                        self.y += 25.982
                if self.index == 3:
                        self.y += 51.962
                if self.index == 4:
                        self.x -= 45
                        self.y += 25.982
                if self.index == 5:
                        self.x -= 45
                        self.y -= 25.982
                

        def sideslip_right(self):
                if self.index == 0:
                        self.x += 45
                        self.y -= 51.962/2
                if self.index == 1:
                        self.x += 45
                        self.y += 25.981
                if self.index == 2:                      
                        self.y += 51.962
                if self.index == 3:
                        self.x -= 45
                        self.y += 51.962/2
                if self.index == 4:
                        self.x -= 45
                        self.y -= 25.982
                if self.index == 5:
                        self.y -= 51.962

        def sideslip_left(self):
                if self.index == 0:
                        self.x -= 45
                        self.y -= 25.982
                if self.index == 1:
                        self.y -= 51.962
                if self.index == 2:
                        self.x += 45
                        self.y -= 25.982
                if self.index == 3:
                        self.x += 45
                        self.y += 25.982
                if self.index == 4:
                        self.y += 51.962
                if self.index == 5:
                        self.x -= 45
                        self.y += 25.982

        def turn_right(self):
                self.index = (self.index + 1) % 6

        def turn_left(self):
                if self.index == 0:
                        self.index = 5
                else:
                        self.index -= 1
                
                
                        
