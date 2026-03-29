import pygame

from constants import *

def leftArrow(screen, x, y, color, width_amt):
    pygame.draw.polygon(screen, color, [
        (x+30, y-20), (x+30, y+20), (x, y+20), (x, y+30), (x-30, y), (x, y-30), (x, y-20)
    ], width_amt)

def rightArrow(screen, x, y, color, width_amt):
    pygame.draw.polygon(screen, color, [
        (x-30, y-20), (x-30, y+20), (x, y+20), (x, y+30), (x+30, y), (x, y-30), (x, y-20)
    ], width_amt)

def upArrow(screen, x, y, color, width_amt):
    pygame.draw.polygon(screen, color, [
        (x+20, y+30), (x-20, y+30), (x-20, y), (x-30, y), (x, y-30), (x+30, y), (x+20, y)
    ], width_amt)

def downArrow(screen, x, y, color, width_amt):
    pygame.draw.polygon(screen, color, [
        (x+20, y-30), (x-20, y-30), (x-20, y), (x-30, y), (x, y+30), (x+30, y), (x+20, y)
    ], width_amt)

def drawArrow(screen, direction, x, y, color, width=0):
    match direction:
        case "L": leftArrow(screen, x, y, color, width)
        case "R": rightArrow(screen, x, y, color, width)
        case "U": upArrow(screen, x, y, color, width)
        case "D": downArrow(screen, x, y, color, width)

def drawStrat(screen, strat, step, color):
    strat_width = 100 * (len(strat)-2)
    col = (SCREEN_WIDTH - strat_width) / 2

    for i in range(1, len(strat)):
        if step > i:
            drawArrow(screen, strat[i], col, STRAT_Y, color)
        else:
            drawArrow(screen, strat[i], col, STRAT_Y, ARROW_COLOR)
        col += 100

def drawCenteredText(screen, font, size, y_cord, text, color, background=None):
    fontObj = pygame.font.SysFont(font, size)
    text_box = fontObj.render(text, True, color, background)
    text_width = text_box.get_size()[0]
    strat_name_x = (SCREEN_WIDTH - text_width) / 2
    screen.blit(text_box, (strat_name_x, y_cord))

def gameOver(screen):
    drawCenteredText(screen, TEXT_FONT, TEXT_SIZE_SMALL, GAME_OVER_Y, 
                    "GAME OVER!", TEXT_COLOR)
    pygame.display.flip()
    pygame.time.wait(2000)
    while pygame.event.get(): pass