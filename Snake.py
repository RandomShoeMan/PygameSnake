import pygame
import random

from pygame import mouse

pygame.init()

screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

start_button = font.render("S T A R T", True, (255, 255, 255))
quit_button = font.render("Q U I T", True, (255, 255, 255))

high_score = 0

underline = pygame.Surface((110, 5))
underline.fill((255, 255, 255))
underline_pos = 140

def game_loop():
    global high_score

    speed = 20
    head = pygame.Surface((20,20))
    head.fill((255,0,0))
    food = pygame.Surface((20,20))
    food.fill((0,255,0))
    tail = pygame.Surface((20,20))
    tail.fill((200,0,0))

    headposx = 400
    headposy = 400

    game_edge_top = 0
    game_edge_bottom = 800
    game_edge_left = 0
    game_edge_right = 800

    taillength = 0
    tail_body = [(headposx, headposy)]

    foodposx = random.randrange(0, 780, 20)
    foodposy = random.randrange(0, 780, 20)

    still = 0
    up = 1
    down = 2
    left = 3
    right = 4

    direction = still

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    direction = up

                elif event.key == pygame.K_s:
                    direction = down

                elif event.key == pygame.K_a:
                    direction = left

                elif event.key == pygame.K_d:
                    direction = right

        if headposy <= game_edge_top:
            headposy = game_edge_bottom - 20

        elif headposy >= game_edge_bottom:
            headposy = game_edge_top + 20

        elif headposx <= game_edge_left:
            headposx = game_edge_right - 20

        elif headposx >= game_edge_right:
            headposx = game_edge_left + 20

        elif direction == up:
            headposy -= speed

        elif direction == down:
            headposy += speed

        elif direction == left:
            headposx -= speed

        elif direction == right:
            headposx += speed

        tail_body.insert(0, (headposx,headposy))

        if len(tail_body) > taillength + 1:
            tail_body.pop()

        food_hitbox = pygame.Rect(foodposx, foodposy, 20, 20)
        head_hitbox = pygame.Rect(headposx, headposy, 20, 20)

        if head_hitbox.colliderect(food_hitbox):
            taillength += 1
            foodposx = random.randrange(0, 780, 20)
            foodposy = random.randrange(0,780, 20)


        screen.fill((0,0,0))

        for i, pos in enumerate(tail_body):
            x, y = pos
            if i == 0:
                screen.blit(head, (x, y))
            else:
                screen.blit(tail, (x, y))

        tail_hitbox = pygame.Rect(x ,y, 20, 20)

        for segment in tail_body[1:]:
            if head_hitbox.colliderect(pygame.Rect(segment[0], segment[1], 20, 20)):
                if taillength > high_score:
                    high_score = taillength
                running = False


        screen.blit(food, (foodposx, foodposy))

        score_text = font.render(str(taillength), True, (255, 255, 255))

        screen.blit(score_text, (50, 50))

        pygame.display.update()
        clock.tick(10)

while True:
    selected_option = 0
    underline_pos = 140
    startmenu = True

    while startmenu:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                startmenu = False
                exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    selected_option = 0

                elif event.key == pygame.K_s:
                    selected_option = 1

                elif event.key == pygame.K_RETURN:
                    if selected_option == 0:
                        game_loop()
                    elif selected_option == 1:
                        pygame.quit()
                        exit()

        high_score_display = font.render(f"High Score: {high_score}", True, (255, 255, 255))

        underline_pos = 130 if selected_option == 0 else 230
        screen.fill((0,0,0))
        screen.blit(start_button, (100, 100))
        screen.blit(quit_button, (100, 200))
        screen.blit(underline, (100, underline_pos))
        screen.blit(high_score_display, (100, 500))

        pygame.display.update()
        clock.tick(60)