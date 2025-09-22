import pygame
from pygame.locals import *
import math
from PlayerOne import *
from Federation import *

class Board:

        def __init__(self, hexsize, gameDisplay):
                self.hexsize = hexsize
                self.playerOne = PlayerOne(12.5, 64.952, Federation(), 0)
                self.x = 0
                self.y = ((self.hexsize/2)*math.sqrt(3))
                self.black = (0,0,0)
                self.gameDisplay = gameDisplay
                self.shipImageP1 = []
                
                
                
                
        def hexagon(self, x, y):
                pointA = (x,y)
                pointB = (x+(self.hexsize/2), y-((self.hexsize/2)*math.sqrt(3)))
                pointC = (x+3*(self.hexsize/2), y-((self.hexsize/2)*math.sqrt(3)))
                pointD = (x+4*(self.hexsize/2), y)
                pointE = (x+3*(self.hexsize/2), y+((self.hexsize/2)*math.sqrt(3)))
                pointF = (x+(self.hexsize/2), y+((self.hexsize/2)*math.sqrt(3)))
                pygame.draw.polygon(self.gameDisplay, (self.black), [pointA, pointB, pointC, pointD, pointE, pointF], 2)

        def hexagon_grid(self):
                x_start = self.x
                y_start = self.y 
                for row in range (33):
                        for col in range (18): 
                           self.hexagon(x_start, y_start)
                           y_start += self.hexsize*math.sqrt(3)
                        x_start += self.hexsize*1.5
                        if row%2 == 0:
                           y_start = self.y+((self.hexsize/2)*math.sqrt(3))
                        else:
                           y_start = self.y
               
                self.gameDisplay.blit(self.playerOne.getShipImage(), (self.playerOne.getX(),self.playerOne.getY()))

        

        def getPlayerOne(self):
                return self.playerOne

        
                
                     
                           
