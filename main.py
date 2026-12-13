
import pygame
import random
import math

pygame.init()

# WINDOW
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Catch the Stars")
clock = pygame.time.Clock()

# FONTS
font = pygame.font.SysFont("comicsansms", 30, bold=True)
big_font = pygame.font.SysFont("comicsansms", 48, bold=True)
small_font = pygame.font.SysFont("comicsansms", 22, bold=True)
title_font = pygame.font.SysFont("comicsansms", 58, bold=True)

WHITE = (255, 255, 255)
GOLD = (255, 220, 140)

PASTELS = [
    (255, 182, 193),
    (255, 218, 185),
    (221, 190, 255),
    (173, 216, 230),
    (255, 255, 180),
    (190, 255, 210)
]

HIGH_SCORE_FILE = "highscore.txt"

try:
    with open(HIGH_SCORE_FILE, "r") as file:
        high_score = int(file.read())
except (ValueError, OSError):
    high_score = 0

# BACKGROUND STARS
sparkles = [
    (random.randint(0, 800),
     random.randint(0, 600),
     random.randint(1, 2))
    for _ in range(120)
]

# GAME SETTINGS
basket = pygame.Rect(350, 520, 110, 32)
basket_speed = 7

STAR_SPEED = 2.5
SPAWN_DELAY = 850
MAX_LIVES = 5

# GAME STATES
game_state = "home"
selected_character = None
paused = False


# ---------------- BACKGROUND ----------------

def draw_background():

    screen.fill((13, 8, 35))

    pygame.draw.circle(screen, (38, 17, 75), (150, 180), 180)
    pygame.draw.circle(screen, (55, 20, 80), (650, 300), 200)
    pygame.draw.circle(screen, (35, 25, 85), (400, 500), 180)
    pygame.draw.circle(screen, (65, 25, 85), (300, 100), 100)

    for x, y, size in sparkles:
        pygame.draw.circle(
            screen, (220, 210, 255), (x, y), size
        )


def draw_button(text, rect, color):

    pygame.draw.rect(screen, color, rect, border_radius=15)
    pygame.draw.rect(screen, WHITE, rect, 2, border_radius=15)

    rendered = font.render(text, True, WHITE)

    screen.blit(
        rendered,
        (
            rect.centerx - rendered.get_width() // 2,
            rect.centery - rendered.get_height() // 2
        )
    )


# ---------------- STARS AND HEARTS ----------------

def draw_star(x, y, color, special=False):

    if special:
        pygame.draw.circle(
            screen, (100, 75, 30),
            (int(x), int(y)), 19
        )

    points = []
    radius = 17 if special else 13
    inner_radius = 8 if special else 6

    for i in range(10):
        angle = math.pi / 5 * i - math.pi / 2
        r = radius if i % 2 == 0 else inner_radius

        points.append((
            x + math.cos(angle) * r,
            y + math.sin(angle) * r
        ))

    pygame.draw.polygon(screen, color, points)


def draw_heart(x, y, color):

    pygame.draw.circle(screen, color, (x - 7, y), 8)
    pygame.draw.circle(screen, color, (x + 7, y), 8)

    pygame.draw.polygon(
        screen, color,
        [(x - 15, y + 3), (x + 15, y + 3), (x, y + 20)]
    )


def draw_bonus_heart(x, y):

    pygame.draw.circle(
        screen, (100, 35, 70),
        (int(x), int(y)), 22
    )

    draw_heart(int(x), int(y), (255, 70, 130))


# ---------------- CHARACTERS ----------------

def draw_bunny(x, y):

    pygame.draw.ellipse(
        screen, (255, 225, 235),
        (x + 35, y - 70, 18, 55)
    )

    pygame.draw.ellipse(
        screen, (255, 225, 235),
        (x + 58, y - 70, 18, 55)
    )

    pygame.draw.ellipse(
        screen, (255, 170, 195),
        (x + 40, y - 62, 8, 35)
    )

    pygame.draw.ellipse(
        screen, (255, 170, 195),
        (x + 63, y - 62, 8, 35)
    )

    pygame.draw.circle(
        screen, (255, 235, 240),
        (x + 55, y - 20), 30
    )

    pygame.draw.circle(screen, (50, 35, 55), (x + 45, y - 23), 3)
    pygame.draw.circle(screen, (50, 35, 55), (x + 65, y - 23), 3)
    pygame.draw.circle(screen, (255, 140, 170), (x + 55, y - 13), 4)

    pygame.draw.circle(screen, (255, 225, 235), (x + 15, y + 15), 10)
    pygame.draw.circle(screen, (255, 225, 235), (x + 95, y + 15), 10)


def draw_robot(x, y):

    pygame.draw.line(
        screen, (120, 210, 255),
        (x + 55, y - 65), (x + 55, y - 85), 4
    )

    pygame.draw.circle(screen, (255, 210, 100), (x + 55, y - 88), 7)

    pygame.draw.rect(
        screen, (100, 185, 235),
        (x + 25, y - 55, 60, 55), border_radius=12
    )

    pygame.draw.rect(
        screen, (190, 235, 255),
        (x + 30, y - 50, 50, 45), border_radius=9
    )

    pygame.draw.circle(screen, (35, 65, 100), (x + 43, y - 33), 5)
    pygame.draw.circle(screen, (35, 65, 100), (x + 67, y - 33), 5)

    pygame.draw.arc(
        screen, (35, 65, 100),
        (x + 43, y - 27, 25, 15), 3.3, 6.1, 2
    )

    pygame.draw.rect(
        screen, (75, 145, 205),
        (x + 32, y + 2, 46, 22), border_radius=6
    )

    pygame.draw.circle(screen, (120, 210, 255), (x + 20, y + 12), 9)
    pygame.draw.circle(screen, (120, 210, 255), (x + 90, y + 12), 9)


def draw_dino(x, y):

    green = (135, 210, 135)
    dark_green = (85, 160, 105)
    belly = (210, 240, 165)

    pygame.draw.polygon(
        screen, green,
        [(x + 25, y - 5), (x - 5, y + 12), (x + 25, y + 18)]
    )

    for i in range(4):
        pygame.draw.polygon(
            screen, dark_green,
            [
                (x + 32 + i * 13, y - 45),
                (x + 40 + i * 13, y - 62),
                (x + 48 + i * 13, y - 45)
            ]
        )

    pygame.draw.ellipse(
        screen, green,
        (x + 25, y - 55, 65, 60)
    )

    pygame.draw.ellipse(
        screen, green,
        (x + 65, y - 32, 30, 22)
    )

    pygame.draw.circle(screen, WHITE, (x + 73, y - 40), 8)
    pygame.draw.circle(screen, (35, 55, 45), (x + 76, y - 40), 4)

    pygame.draw.arc(
        screen, (50, 90, 65),
        (x + 65, y - 25, 23, 12), 3.2, 6.0, 2
    )

    pygame.draw.ellipse(screen, belly, (x + 38, y - 5, 40, 30))
    pygame.draw.circle(screen, green, (x + 30, y + 5), 8)
    pygame.draw.circle(screen, green, (x + 82, y + 5), 8)


def draw_character(x, y):

    if selected_character == "Bunny":
        draw_bunny(x, y)

    elif selected_character == "Robot":
        draw_robot(x, y)

    elif selected_character == "Dino":
        draw_dino(x, y)


# Smaller character previews for home screen
def draw_character_preview(character, center_x, center_y):

    global screen

    preview = pygame.Surface((140, 140), pygame.SRCALPHA)

    original_screen = screen
    screen = preview

    if character == "Bunny":
        draw_bunny(20, 105)

    elif character == "Robot":
        draw_robot(20, 105)

    elif character == "Dino":
        draw_dino(20, 105)

    screen = original_screen

    preview = pygame.transform.smoothscale(preview, (100, 100))

    screen.blit(
        preview,
        (center_x - 50, center_y - 50)
    )


def draw_basket():

    pygame.draw.rect(
        screen, (220, 160, 190),
        basket, border_radius=8
    )

    pygame.draw.rect(
        screen, (255, 210, 230),
        basket, 4, border_radius=8
    )


# ---------------- HIGH SCORE ----------------

def save_high_score():

    try:
        with open(HIGH_SCORE_FILE, "w") as file:
            file.write(str(high_score))
    except OSError:
        pass


# ---------------- RESET GAME ----------------

def reset_game():

    global score, lives, stars, last_star, paused

    score = 0
    lives = 3
    stars = []
    paused = False
    last_star = pygame.time.get_ticks()
    basket.x = 350


# ---------------- HOME SCREEN ----------------

def draw_home_screen():

    draw_background()

    title = title_font.render(
        "CATCH THE STARS", True, (255, 210, 235)
    )

    screen.blit(
        title,
        (400 - title.get_width() // 2, 30)
    )

    subtitle = small_font.render(
        "Choose your little star catcher!",
        True, (225, 210, 255)
    )

    screen.blit(
        subtitle,
        (400 - subtitle.get_width() // 2, 110)
    )

    best_text = small_font.render(
        f"BEST SCORE: {high_score}",
        True, GOLD
    )

    screen.blit(best_text, (570, 155))

    boxes = [
        pygame.Rect(45, 205, 220, 220),
        pygame.Rect(290, 205, 220, 220),
        pygame.Rect(535, 205, 220, 220)
    ]

    colors = [
        (100, 55, 105),
        (45, 80, 130),
        (55, 105, 75)
    ]

    names = ["BUNNY", "ROBOT", "DINO"]
    characters = ["Bunny", "Robot", "Dino"]

    for i, box in enumerate(boxes):

        pygame.draw.rect(
            screen, colors[i],
            box, border_radius=22
        )

        if selected_character == characters[i]:
            pygame.draw.rect(
                screen, (255, 220, 130),
                box, 5, border_radius=22
            )
        else:
            pygame.draw.rect(
                screen, (220, 210, 255),
                box, 2, border_radius=22
            )

        # Small character preview inside each card
        draw_character_preview(
            characters[i],
            box.centerx,
            295
        )

        name_text = font.render(names[i], True, WHITE)

        screen.blit(
            name_text,
            (
                box.centerx - name_text.get_width() // 2,
                365
            )
        )

        if selected_character == characters[i]:

            selected_text = small_font.render(
                "SELECTED!", True, GOLD
            )

            screen.blit(
                selected_text,
                (
                    box.centerx - selected_text.get_width() // 2,
                    395
                )
            )

    play_button = pygame.Rect(205, 465, 185, 60)
    instructions_button = pygame.Rect(410, 465, 185, 60)
    quit_button = pygame.Rect(625, 475, 110, 45)

    draw_button(
        "PLAY", play_button,
        (155, 95, 190) if selected_character else (95, 80, 115)
    )

    draw_button("HELP", instructions_button, (85, 95, 155))
    draw_button("QUIT", quit_button, (130, 75, 115))

    if selected_character is None:

        hint = small_font.render(
            "Select a character first!",
            True, (255, 220, 180)
        )

        screen.blit(
            hint,
            (400 - hint.get_width() // 2, 540)
        )

    return boxes, play_button, instructions_button, quit_button


# ---------------- INSTRUCTIONS ----------------

def draw_instructions_screen():

    draw_background()

    title = big_font.render(
        "HOW TO PLAY", True, (255, 210, 235)
    )

    screen.blit(title, (260, 75))

    instructions = [
        "Catch pastel stars to earn 1 point.",
        "Catch GOLDEN stars to earn 5 points!",
        "Catch pink hearts to gain an extra life.",
        "You start with 3 lives.",
        "Missing a star costs one life.",
        "Use LEFT and RIGHT arrows to move.",
        "Press P or ESC to pause and resume."
    ]

    y = 175

    for line in instructions:

        text = small_font.render(line, True, WHITE)
        screen.blit(text, (125, y))
        y += 43

    back_button = pygame.Rect(300, 500, 200, 55)

    draw_button("BACK", back_button, (110, 75, 155))

    return back_button


# ---------------- PAUSE BUTTON ----------------

def draw_pause_button():

    button = pygame.Rect(350, 15, 100, 40)

    pygame.draw.rect(
        screen, (110, 75, 155),
        button, border_radius=10
    )

    label = "RESUME" if paused else "PAUSE"

    text = small_font.render(label, True, WHITE)

    screen.blit(
        text,
        (
            button.centerx - text.get_width() // 2,
            button.centery - text.get_height() // 2
        )
    )

    return button


# ---------------- GAMEPLAY ----------------

reset_game()
running = True

while running:

    clock.tick(60)

    if game_state == "home":

        character_boxes, play_button, instructions_button, quit_button = draw_home_screen()

    elif game_state == "instructions":

        back_button = draw_instructions_screen()

    elif game_state in ("playing", "game_over"):

        draw_background()

        if game_state == "playing" and not paused:

            keys = pygame.key.get_pressed()

            if keys[pygame.K_LEFT] and basket.x > 0:
                basket.x -= basket_speed

            if keys[pygame.K_RIGHT] and basket.x < 690:
                basket.x += basket_speed

            current_time = pygame.time.get_ticks()

            if current_time - last_star > SPAWN_DELAY:

                chance = random.random()

                if chance < 0.12:
                    item_type = "golden"
                    color = (255, 210, 60)

                elif chance < 0.20:
                    item_type = "heart"
                    color = (255, 70, 130)

                else:
                    item_type = "normal"
                    color = random.choice(PASTELS)

                stars.append({
                    "x": random.randint(20, 780),
                    "y": -20,
                    "type": item_type,
                    "color": color
                })

                last_star = current_time

            for star in stars[:]:

                star["y"] += STAR_SPEED

                x = star["x"]
                y = int(star["y"])

                if star["type"] == "heart":
                    draw_bonus_heart(x, y)

                elif star["type"] == "golden":
                    draw_star(x, y, star["color"], True)

                else:
                    draw_star(x, y, star["color"])

                item_rect = pygame.Rect(x - 15, y - 15, 30, 30)

                if item_rect.colliderect(basket):

                    if star["type"] == "golden":
                        score += 5

                    elif star["type"] == "heart":
                        lives = min(MAX_LIVES, lives + 1)

                    else:
                        score += 1

                    stars.remove(star)

                    if score > high_score:
                        high_score = score
                        save_high_score()

                elif star["y"] > 620:

                    if star["type"] != "heart":
                        lives -= 1

                    stars.remove(star)

            if lives <= 0:
                game_state = "game_over"

        else:

            for star in stars:

                x = star["x"]
                y = int(star["y"])

                if star["type"] == "heart":
                    draw_bonus_heart(x, y)

                elif star["type"] == "golden":
                    draw_star(x, y, star["color"], True)

                else:
                    draw_star(x, y, star["color"])

        draw_character(basket.x, 510)
        draw_basket()

        for i in range(lives):
            draw_heart(35 + i * 38, 35, (255, 100, 150))

        score_text = font.render(
            f"Score: {score}", True, WHITE
        )

        screen.blit(score_text, (640, 20))

        best_text = small_font.render(
            f"Best: {high_score}", True, GOLD
        )

        screen.blit(best_text, (650, 58))

        if game_state == "playing":

            pause_button = draw_pause_button()

            if paused:

                overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
                overlay.fill((5, 5, 20, 175))
                screen.blit(overlay, (0, 0))

                pause_title = big_font.render(
                    "PAUSED", True, (255, 210, 235)
                )

                screen.blit(
                    pause_title,
                    (400 - pause_title.get_width() // 2, 235)
                )

                resume_text = font.render(
                    "Press P or ESC to resume",
                    True, WHITE
                )

                screen.blit(
                    resume_text,
                    (400 - resume_text.get_width() // 2, 315)
                )

                draw_pause_button()

        elif game_state == "game_over":

            overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
            overlay.fill((5, 5, 20, 175))
            screen.blit(overlay, (0, 0))

            title = big_font.render(
                "GAME OVER", True, (255, 190, 220)
            )

            screen.blit(title, (245, 190))

            final_score = font.render(
                f"Your Score: {score}", True, WHITE
            )

            screen.blit(final_score, (310, 275))

            best_score = font.render(
                f"High Score: {high_score}", True, GOLD
            )

            screen.blit(best_score, (290, 325))

            if score == high_score and score > 0:

                new_record = small_font.render(
                    "NEW HIGH SCORE!", True, (255, 190, 220)
                )

                screen.blit(new_record, (325, 385))

            retry_button = pygame.Rect(300, 440, 200, 60)

            draw_button("RETRY", retry_button, (180, 120, 220))

    # ---------------- EVENTS ----------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_state == "playing":

                if event.key in (pygame.K_p, pygame.K_ESCAPE):
                    paused = not paused

        if event.type == pygame.MOUSEBUTTONDOWN:

            if game_state == "home":

                for i, box in enumerate(character_boxes):

                    if box.collidepoint(event.pos):

                        selected_character = [
                            "Bunny", "Robot", "Dino"
                        ][i]

                if play_button.collidepoint(event.pos):

                    if selected_character is not None:
                        reset_game()
                        game_state = "playing"

                elif instructions_button.collidepoint(event.pos):
                    game_state = "instructions"

                elif quit_button.collidepoint(event.pos):
                    running = False

            elif game_state == "instructions":

                if back_button.collidepoint(event.pos):
                    game_state = "home"

            elif game_state == "playing":

                if pause_button.collidepoint(event.pos):
                    paused = not paused

            elif game_state == "game_over":

                if retry_button.collidepoint(event.pos):
                    reset_game()
                    game_state = "home"

    pygame.display.update()

pygame.quit()
