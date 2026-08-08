import math
import random
import sys
import pygame

pygame.init()

# -------------------- SETTINGS --------------------
WIDTH, HEIGHT = 1000, 700
CELL = 25
GRID_W = WIDTH // CELL
GRID_H = HEIGHT // CELL
FPS = 60

BG = (12, 18, 15)
GRID = (25, 38, 28)
TEXT = (235, 240, 230)
FOOD = (220, 55, 45)

LEVEL_COLORS = {
    1: (70, 190, 85),
    2: (55, 180, 120),
    3: (55, 160, 185),
    4: (125, 105, 210),
    5: (225, 150, 55),
    6: (220, 75, 55),
}

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Quest - Realistic Edition")
clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 25, bold=True)
small = pygame.font.SysFont("arial", 18)
title_font = pygame.font.SysFont("arial", 58, bold=True)


def difficulty(score):
    return min(score // 5 + 1, 6)


def speed(level):
    return {1: 7, 2: 9, 3: 11, 4: 13, 5: 15, 6: 18}[level]


def snake_color(level):
    return LEVEL_COLORS[level]


def new_food(snake):
    while True:
        p = (random.randrange(GRID_W), random.randrange(GRID_H))
        if p not in snake:
            return p


def reset():
    snake = [(GRID_W // 2, GRID_H // 2),
             (GRID_W // 2 - 1, GRID_H // 2),
             (GRID_W // 2 - 2, GRID_H // 2)]
    return snake, (1, 0), new_food(snake), 0, False, False


def draw_background():
    screen.fill(BG)
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, GRID, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL):
        pygame.draw.line(screen, GRID, (0, y), (WIDTH, y))


def draw_realistic_snake(snake, level, direction):
    base = snake_color(level)

    # Draw tail to head so the head sits above the body.
    for i in range(len(snake) - 1, -1, -1):
        gx, gy = snake[i]
        cx = gx * CELL + CELL // 2
        cy = gy * CELL + CELL // 2

        # Slight taper toward the tail.
        radius = max(6, int(CELL * (0.43 - min(i, 12) * 0.012)))

        # Soft shadow.
        pygame.draw.circle(screen, (5, 8, 6), (cx + 2, cy + 3), radius + 2)

        # Scale-like body appearance using layered circles.
        shade = max(0, 25 - i * 2)
        body = tuple(min(255, max(0, c + shade)) for c in base)
        pygame.draw.circle(screen, body, (cx, cy), radius)

        # Small highlight for a glossy/scaly look.
        pygame.draw.arc(
            screen, tuple(min(255, c + 55) for c in body),
            (cx - radius + 2, cy - radius + 2, radius * 2 - 4, radius * 2 - 4),
            math.radians(200), math.radians(320), 2
        )

    # Head
    hx, hy = snake[0]
    cx, cy = hx * CELL + CELL // 2, hy * CELL + CELL // 2
    head_r = CELL // 2 - 1
    head = tuple(min(255, c + 25) for c in base)

    pygame.draw.circle(screen, (5, 8, 6), (cx + 2, cy + 3), head_r + 2)
    pygame.draw.circle(screen, head, (cx, cy), head_r)

    # Eyes placed according to direction.
    dx, dy = direction
    px, py = -dy, dx
    eye1 = (cx + dx * 6 + px * 5, cy + dy * 6 + py * 5)
    eye2 = (cx + dx * 6 - px * 5, cy + dy * 6 - py * 5)
    for ex, ey in (eye1, eye2):
        pygame.draw.circle(screen, (245, 245, 210), (ex, ey), 3)
        pygame.draw.circle(screen, (15, 15, 12), (ex + dx, ey + dy), 1)

    # Tongue when moving.
    tx, ty = cx + dx * 14, cy + dy * 14
    pygame.draw.line(screen, (210, 55, 65), (cx + dx * 9, cy + dy * 9), (tx, ty), 2)
    pygame.draw.line(screen, (210, 55, 65), (tx, ty), (tx - dx * 4 + px * 3, ty - dy * 4 + py * 3), 1)
    pygame.draw.line(screen, (210, 55, 65), (tx, ty), (tx - dx * 4 - px * 3, ty - dy * 4 - py * 3), 1)


def draw_apple(food):
    gx, gy = food
    cx, cy = gx * CELL + CELL // 2, gy * CELL + CELL // 2
    pygame.draw.circle(screen, (80, 20, 20), (cx + 2, cy + 3), 10)
    pygame.draw.circle(screen, FOOD, (cx, cy), 10)
    pygame.draw.arc(screen, (255, 130, 120), (cx - 7, cy - 7, 12, 12), 2.5, 5.2, 2)
    pygame.draw.line(screen, (70, 45, 20), (cx, cy - 9), (cx + 2, cy - 15), 2)
    pygame.draw.ellipse(screen, (75, 150, 65), (cx + 1, cy - 15, 9, 5))


def draw_ui(score, best, level):
    pygame.draw.rect(screen, (8, 12, 10), (12, 12, 250, 82), border_radius=12)
    pygame.draw.rect(screen, (55, 75, 58), (12, 12, 250, 82), 1, border_radius=12)

    screen.blit(font.render(f"SCORE  {score}", True, TEXT), (25, 20))
    screen.blit(small.render(f"BEST  {best}", True, (245, 210, 80)), (25, 55))
    lvl = font.render(f"LEVEL {level}", True, snake_color(level))
    screen.blit(lvl, (WIDTH - lvl.get_width() - 25, 22))
    screen.blit(small.render("WASD / Arrow Keys   •   P Pause   •   R Restart", True, TEXT),
                (WIDTH // 2 - 205, HEIGHT - 30))


def overlay_message(title, lines):
    shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 165))
    screen.blit(shade, (0, 0))
    t = title_font.render(title, True, TEXT)
    screen.blit(t, (WIDTH // 2 - t.get_width() // 2, HEIGHT // 2 - 100))
    for n, line in enumerate(lines):
        s = font.render(line, True, TEXT)
        screen.blit(s, (WIDTH // 2 - s.get_width() // 2, HEIGHT // 2 + n * 42))


snake, direction, food, score, game_over, paused = reset()
best = 0
move_accumulator = 0.0

running = True
while running:
    dt = clock.tick(FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_p and not game_over:
                paused = not paused

            if event.key == pygame.K_r and game_over:
                snake, direction, food, score, game_over, paused = reset()
                move_accumulator = 0.0

            if not game_over and not paused:
                if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, 1):
                    direction = (0, -1)
                elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -1):
                    direction = (0, 1)
                elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (1, 0):
                    direction = (-1, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                    direction = (1, 0)

    level = difficulty(score)

    if not game_over and not paused:
        move_accumulator += dt
        interval = 1.0 / speed(level)

        while move_accumulator >= interval:
            move_accumulator -= interval
            hx, hy = snake[0]
            dx, dy = direction
            head = (hx + dx, hy + dy)

            if (head[0] < 0 or head[0] >= GRID_W or
                    head[1] < 0 or head[1] >= GRID_H or head in snake):
                game_over = True
                break

            snake.insert(0, head)

            if head == food:
                score += 1
                best = max(best, score)
                food = new_food(snake)
            else:
                snake.pop()

    draw_background()
    draw_apple(food)
    draw_realistic_snake(snake, level, direction)
    draw_ui(score, best, level)

    if paused:
        overlay_message("PAUSED", ["Press P to continue"])

    if game_over:
        overlay_message("GAME OVER", [f"Score: {score}   Best: {best}", "Press R to restart • ESC to quit"])

    pygame.display.flip()

pygame.quit()
sys.exit()
