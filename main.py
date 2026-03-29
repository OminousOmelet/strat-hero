import pygame, random

from constants import *
from functions import *

def main():
    print("Starting strat-hero...")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    arrow_keys = {"L": pygame.K_a, "R": pygame.K_d, "U": pygame.K_w, "D": pygame.K_s}
    
    score, score_temp = 0, 0
    timer = TIMER
    blink_timer = BLINK_TIMER
    step = 1 # index for current arrow in strat to check
    step_color = VALID_COLOR

    strat = STRAT_LIST[random.randint(0, len(STRAT_LIST)-1)]
    while True: 
        screen.fill(BACKGROUND_COLOR)
        drawCenteredText(screen, TEXT_FONT, TEXT_SIZE_BIG, STRAT_NAME_Y, strat[0], TEXT_COLOR)
        text = f"Score: {score}  Time: {timer: .2f} secs"
        drawCenteredText(screen, TEXT_FONT, TEXT_SIZE_SMALL, SCORE_TIME_Y, 
                         text, TEXT_COLOR, BACKGROUND_COLOR)

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN: # Detect single key press
                if event.key in arrow_keys.values(): 
                    # list comp for grabbing direction key from arrow_keys
                    pick = [k for k, v in arrow_keys.items() if v == event.key][0]
                    # prevent potential index out-of-range error
                    safe_step = step if step < len(strat) else len(strat)-1                    
                    
                    if pick != strat[safe_step]:
                        pygame.event.set_blocked(pygame.KEYDOWN)
                        score_temp = 0
                        blink_timer = 0
                        step_color = INVALID_COLOR
                    else:
                        step += 1
                        score_temp += 1
                        if step >= len(strat):
                            pygame.event.set_blocked(pygame.KEYDOWN)
                            score += score_temp
                            score_temp = 0
                            blink_timer = 0
                            step_color = CLEARED_COLOR
                while pygame.event.get(): pass # flush input buffer

            if event.type == pygame.QUIT:
                return
        
        drawStrat(screen, strat, step, step_color)
        dt = clock.tick(60) / 1000
        timer -= dt
        pygame.display.flip()
        
        blink_timer += dt
        if blink_timer < BLINK_TIMER:
            continue

        if step_color != VALID_COLOR:
            step = 1
            if step_color == CLEARED_COLOR:
                strat = STRAT_LIST[random.randint(0, len(STRAT_LIST)-1)]
            step_color = VALID_COLOR

        pygame.event.set_allowed(pygame.KEYDOWN)
        if timer <= 0:
            gameOver(screen)
            strat = STRAT_LIST[random.randint(0, len(STRAT_LIST)-1)]
            score, score_temp = 0, 0
            step = 1
            timer = TIMER

if __name__ == "__main__":
    main()