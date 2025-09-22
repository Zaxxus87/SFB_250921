import pygame
from pygame.locals import *
import math
from Board import *

pygame.init()   #creates instance of pygame - important

display_width = 1500
display_height = 970

black = (0,0,0)
white = (255,255,255)
red = (255,0,0)



#set up windows/surfaces/frames
########################################tuple####
gameDisplay = pygame.display.set_mode((display_width,display_height))
pygame.display.set_caption('STAR FLEET BATTLES')

game_board = Board(30, gameDisplay)



clock = pygame.time.Clock()

#game loop
crashed = False
while not crashed:
        for event in pygame.event.get(): #creates a list of events per frame
                if event.type == pygame.QUIT or (event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE):
                        crashed = True
                elif event.type==KEYDOWN:
                        if event.key==K_UP:
                                game_board.getPlayerOne().move_normal()
                        if event.key==K_RIGHT:
                                game_board.getPlayerOne().sideslip_right()
                        if event.key==K_LEFT:
                                game_board.getPlayerOne().sideslip_left()
                        if event.key==K_r:
                                game_board.getPlayerOne().turn_right()
                        if event.key==K_e:
                                game_board.getPlayerOne().turn_left()
                       
                
        
        gameDisplay.fill(white)       
        game_board.hexagon_grid()
        pygame.display.update()
        clock.tick(60) #parameter is frames per second


pygame.quit()
quit()

