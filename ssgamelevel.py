import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Spaceship vs Comets - Levels")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SHIP_COLOR = (0, 180, 255)
COMET_COLOR = (255, 100, 0)
BUTTON_COLOR = (0, 255, 120)
BUTTON_HOVER = (0, 200, 100)
MISSILE_COLOR = (255, 255, 50)
GREEN = (0, 255, 0)

# Spaceship properties
ship_width, ship_height = 60, 40
ship_speed = 10

# Comet properties
comet_width, comet_height = 40, 40
comet_spawn_delay = 30  # frames

# Missile properties
missile_width, missile_height = 8, 26
missile_speed = 14

# Levels
LEVELS = [
    {"speed": 6,  "threshold": 100, "label": "Level 1"},
    {"speed": 11, "threshold": 200, "label": "Level 2"},
    {"speed": 16, "threshold": 300, "label": "Level 3"},
]
WIN_SCORE = LEVELS[-1]["threshold"]

# Fonts
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 80)
level_font = pygame.font.SysFont(None, 45)

clock = pygame.time.Clock()

def draw_ship(ship_x, ship_y):
    pygame.draw.polygon(
        screen,
        SHIP_COLOR,
        [
            (ship_x, ship_y + ship_height),
            (ship_x + ship_width // 2, ship_y),
            (ship_x + ship_width, ship_y + ship_height)
        ]
    )

def draw_comets(comet_list):
    for comet in comet_list:
        pygame.draw.ellipse(
            screen,
            COMET_COLOR,
            (comet["x"], comet["y"], comet_width, comet_height)
        )

def draw_missiles(missile_list):
    for missile in missile_list:
        pygame.draw.rect(
            screen,
            MISSILE_COLOR,
            (missile["x"], missile["y"], missile_width, missile_height)
        )

def draw_score(score, level):
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (20, 20))
    level_text = level_font.render(f"{LEVELS[level]['label']}", True, GREEN)
    screen.blit(level_text, (WIDTH-180, 20))

def show_start_screen():
    screen.fill(BLACK)
    title = big_font.render("Spaceship vs Comets", True, SHIP_COLOR)
    prompt = font.render("Press [SPACE] or Click Play to Start", True, WHITE)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//2 - 150))
    screen.blit(prompt, (WIDTH//2 - prompt.get_width()//2, HEIGHT//2 - 70))
    # Draw Play Button
    btn_w, btn_h = 200, 70
    btn_x, btn_y = WIDTH//2 - btn_w//2, HEIGHT//2
    mouse_pos = pygame.mouse.get_pos()
    btn_rect = pygame.Rect(btn_x, btn_y, btn_w, btn_h)
    color = BUTTON_HOVER if btn_rect.collidepoint(mouse_pos) else BUTTON_COLOR
    pygame.draw.rect(screen, color, btn_rect)
    play_text = font.render("PLAY", True, BLACK)
    screen.blit(play_text, (btn_x + (btn_w-play_text.get_width())//2, btn_y + (btn_h-play_text.get_height())//2))
    pygame.display.flip()
    return btn_rect

def show_game_over_screen(score, level):
    screen.fill(BLACK)
    over_text = font.render("Game Over!", True, COMET_COLOR)
    score_text = font.render(f"Final Score: {score}", True, WHITE)
    prompt = font.render("Press [SPACE] or Click Play to Restart", True, WHITE)
    level_text = level_font.render(f"{LEVELS[level]['label']}", True, GREEN)
    screen.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//2 - 120))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 - 60))
    screen.blit(level_text, (WIDTH//2 - level_text.get_width()//2, HEIGHT//2 - 10))
    screen.blit(prompt, (WIDTH//2 - prompt.get_width()//2, HEIGHT//2 + 40))
    # Draw Play Button
    btn_w, btn_h = 200, 70
    btn_x, btn_y = WIDTH//2 - btn_w//2, HEIGHT//2 + 90
    mouse_pos = pygame.mouse.get_pos()
    btn_rect = pygame.Rect(btn_x, btn_y, btn_w, btn_h)
    color = BUTTON_HOVER if btn_rect.collidepoint(mouse_pos) else BUTTON_COLOR
    pygame.draw.rect(screen, color, btn_rect)
    play_text = font.render("PLAY", True, BLACK)
    screen.blit(play_text, (btn_x + (btn_w-play_text.get_width())//2, btn_y + (btn_h-play_text.get_height())//2))
    pygame.display.flip()
    return btn_rect

def show_win_screen():
    screen.fill(BLACK)
    win_text = big_font.render("YOU WIN!", True, GREEN)
    restart_text = font.render("Press [SPACE] or Click Play to Restart", True, WHITE)
    screen.blit(win_text, (WIDTH//2 - win_text.get_width()//2, HEIGHT//2 - 80))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 10))
    # Draw Play Button
    btn_w, btn_h = 200, 70
    btn_x, btn_y = WIDTH//2 - btn_w//2, HEIGHT//2 + 70
    mouse_pos = pygame.mouse.get_pos()
    btn_rect = pygame.Rect(btn_x, btn_y, btn_w, btn_h)
    color = BUTTON_HOVER if btn_rect.collidepoint(mouse_pos) else BUTTON_COLOR
    pygame.draw.rect(screen, color, btn_rect)
    play_text = font.render("PLAY", True, BLACK)
    screen.blit(play_text, (btn_x + (btn_w-play_text.get_width())//2, btn_y + (btn_h-play_text.get_height())//2))
    pygame.display.flip()
    return btn_rect

def reset_game():
    ship_x = WIDTH // 2 - ship_width // 2
    ship_y = HEIGHT - ship_height - 20
    comet_list = []
    frame_count = 0
    score = 0
    missile_list = []
    level = 0
    return ship_x, ship_y, comet_list, frame_count, score, missile_list, level

def run_game():
    ship_x, ship_y, comet_list, frame_count, score, missile_list, level = reset_game()
    running = True
    game_over = False
    game_win = False

    while running:
        clock.tick(60)
        frame_count += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            # Shoot missile on space bar
            if event.type == pygame.KEYDOWN and not game_over and not game_win:
                if event.key == pygame.K_SPACE:
                    missile_x = ship_x + ship_width // 2 - missile_width // 2
                    missile_y = ship_y - missile_height
                    missile_list.append({"x": missile_x, "y": missile_y})

        if not game_over and not game_win:
            # Move spaceship
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and ship_x > 0:
                ship_x -= ship_speed
            if keys[pygame.K_RIGHT] and ship_x < WIDTH - ship_width:
                ship_x += ship_speed

            # Spawn comets
            if frame_count % comet_spawn_delay == 0:
                comet_x = random.randint(0, WIDTH - comet_width)
                comet_list.append({"x": comet_x, "y": -comet_height})

            # Move comets
            comet_speed = LEVELS[level]["speed"]
            for comet in comet_list:
                comet["y"] += comet_speed

            # Move missiles
            for missile in missile_list:
                missile["y"] -= missile_speed

            # Remove missiles out of bounds
            missile_list = [m for m in missile_list if m["y"] + missile_height > 0]

            # Remove comets that passed the bottom
            missed_comets = [c for c in comet_list if c["y"] > HEIGHT]
            comet_list = [c for c in comet_list if c["y"] <= HEIGHT]
            score += len(missed_comets)

            # Check for collision (spaceship/comet)
            ship_rect = pygame.Rect(ship_x, ship_y, ship_width, ship_height)
            for comet in comet_list:
                comet_rect = pygame.Rect(comet["x"], comet["y"], comet_width, comet_height)
                if ship_rect.colliderect(comet_rect):
                    game_over = True
                    break

            # Check for collision (missile/comet)
            new_comet_list = []
            for comet in comet_list:
                comet_rect = pygame.Rect(comet["x"], comet["y"], comet_width, comet_height)
                hit = False
                for missile in missile_list:
                    missile_rect = pygame.Rect(missile["x"], missile["y"], missile_width, missile_height)
                    if missile_rect.colliderect(comet_rect):
                        hit = True
                        score += 2  # Award points for shooting a comet
                        missile_list.remove(missile)
                        break
                if not hit:
                    new_comet_list.append(comet)
            comet_list = new_comet_list

            # Level advancement and win detection
            if score >= LEVELS[level]["threshold"]:
                if level < len(LEVELS) - 1:
                    level += 1
                    # Reset comets and missiles for next level
                    comet_list = []
                    missile_list = []
                    frame_count = 0
                else:
                    game_win = True

            # Draw everything
            screen.fill(BLACK)
            draw_ship(ship_x, ship_y)
            draw_comets(comet_list)
            draw_missiles(missile_list)
            draw_score(score, level)
            pygame.display.flip()
        elif game_over:
            btn_rect = show_game_over_screen(score, level)
            waiting_restart = True
            while waiting_restart:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            return  # Restart
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if btn_rect.collidepoint(event.pos):
                            return  # Restart
                pygame.time.wait(10)
            break
        elif game_win:
            btn_rect = show_win_screen()
            waiting_restart = True
            while waiting_restart:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            return  # Restart
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if btn_rect.collidepoint(event.pos):
                            return  # Restart
                pygame.time.wait(10)
            break

def main():
    # Start Screen
    while True:
        btn_rect = show_start_screen()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    run_game()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_rect.collidepoint(event.pos):
                    run_game()

if __name__ == "__main__":
    main()
