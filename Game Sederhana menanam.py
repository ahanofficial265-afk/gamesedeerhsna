
import pygame
import sys
import time

# =====================================
# MINI FARMING GAME
# Pemrograman Game - Python & Pygame
# =====================================

pygame.init()

# Pengaturan layar
WIDTH = 900
HEIGHT = 600
TILE_SIZE = 60
COLS = 10
ROWS = 7

FIELD_X = 240
FIELD_Y = 130

FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Farming Game")

clock = pygame.time.Clock()

# Warna
WHITE = (245, 245, 235)
BLACK = (35, 35, 35)
GREEN = (82, 156, 76)
DARK_GREEN = (43, 112, 57)
BROWN = (130, 86, 48)
DARK_BROWN = (92, 58, 35)
BLUE = (76, 151, 210)
YELLOW = (244, 204, 78)
RED = (205, 78, 67)

# Font
font = pygame.font.SysFont("arial", 22)
small_font = pygame.font.SysFont("arial", 16)
title_font = pygame.font.SysFont(
    "arial", 34, bold=True
)

# Pemain
player = pygame.Rect(90, 300, 38, 48)
player_speed = 4

# Membuat lahan pertanian
field = [
    [
        {
            "state": "grass",
            "planted_at": 0,
            "watered": False
        }
        for col in range(COLS)
    ]
    for row in range(ROWS)
]

coins = 0

message = "Selamat datang di Mini Farming Game!"
message_until = time.time() + 4


# =====================================
# FUNGSI PESAN
# =====================================

def show_message(text):
    global message, message_until

    message = text
    message_until = time.time() + 2.5


# =====================================
# MENCARI PETAK DI DEPAN PEMAIN
# =====================================

def player_tile():

    center_x, center_y = player.center

    col = int(
        (center_x - FIELD_X) // TILE_SIZE
    )

    row = int(
        (center_y - FIELD_Y) // TILE_SIZE
    )

    if 0 <= col < COLS and 0 <= row < ROWS:
        return row, col

    return None


# =====================================
# MENGGAMBAR LAHAN
# =====================================

def draw_field():

    now = time.time()

    for row in range(ROWS):

        for col in range(COLS):

            x = FIELD_X + col * TILE_SIZE
            y = FIELD_Y + row * TILE_SIZE

            tile = field[row][col]
            state = tile["state"]

            if state == "grass":
                color = GREEN

            elif state == "soil":
                color = BROWN

            else:
                color = DARK_BROWN

            pygame.draw.rect(
                screen,
                color,
                (x, y, TILE_SIZE, TILE_SIZE)
            )

            pygame.draw.rect(
                screen,
                (65, 95, 55),
                (x, y, TILE_SIZE, TILE_SIZE),
                2
            )

            # Menggambar tanaman
            if state == "planted":

                age = now - tile["planted_at"]

                if age < 8:
                    plant_color = DARK_GREEN
                    stem_height = 15
                else:
                    plant_color = YELLOW
                    stem_height = 30

                pygame.draw.line(
                    screen,
                    plant_color,
                    (x + 30, y + 45),
                    (x + 30, y + 45 - stem_height),
                    5
                )

                pygame.draw.circle(
                    screen,
                    plant_color,
                    (x + 20, y + 35 - stem_height // 2),
                    8
                )

                pygame.draw.circle(
                    screen,
                    plant_color,
                    (x + 40, y + 35 - stem_height // 2),
                    8
                )

                if age >= 8:

                    pygame.draw.circle(
                        screen,
                        RED,
                        (x + 30, y + 15),
                        7
                    )

            # Tanda tanaman sudah disiram
            if tile["watered"]:

                pygame.draw.circle(
                    screen,
                    BLUE,
                    (x + 49, y + 49),
                    5
                )


# =====================================
# MENGGAMBAR PEMAIN
# =====================================

def draw_player():

    pygame.draw.rect(
        screen,
        BLUE,
        player,
        border_radius=8
    )

    pygame.draw.circle(
        screen,
        (240, 190, 145),
        (player.centerx, player.y + 8),
        13
    )

    pygame.draw.rect(
        screen,
        (40, 70, 120),
        (
            player.x + 5,
            player.y + 27,
            28,
            17
        ),
        border_radius=4
    )


# =====================================
# TAMPILAN INFORMASI GAME
# =====================================

def draw_ui():

    pygame.draw.rect(
        screen,
        (238, 226, 190),
        (0, 0, WIDTH, 92)
    )

    title = title_font.render(
        "MINI FARMING GAME",
        True,
        DARK_GREEN
    )

    screen.blit(title, (24, 12))

    info = font.render(
        f"Koin: {coins}",
        True,
        BLACK
    )

    screen.blit(info, (WIDTH - 150, 20))

    controls = small_font.render(
        "WASD/Panah: Gerak | SPACE: Cangkul | "
        "E: Tanam | Q: Siram | F: Panen | ESC: Keluar",
        True,
        BLACK
    )

    screen.blit(controls, (24, 62))

    if time.time() < message_until:

        box = pygame.Rect(
            20,
            HEIGHT - 58,
            WIDTH - 40,
            38
        )

        pygame.draw.rect(
            screen,
            WHITE,
            box,
            border_radius=8
        )

        pygame.draw.rect(
            screen,
            DARK_GREEN,
            box,
            2,
            border_radius=8
        )

        screen.blit(
            small_font.render(message, True, BLACK),
            (32, HEIGHT - 47)
        )


# =====================================
# SISTEM AKSI PERTANIAN
# =====================================

def handle_action(key):

    global coins

    target = player_tile()

    if target is None:

        show_message(
            "Dekati lahan terlebih dahulu."
        )

        return

    row, col = target

    tile = field[row][col]
    state = tile["state"]

    # Mencangkul
    if key == pygame.K_SPACE:

        if state == "grass":

            tile["state"] = "soil"

            show_message(
                "Petak berhasil dicangkul!"
            )

        else:

            show_message(
                "Petak ini sudah dicangkul."
            )

    # Menanam
    elif key == pygame.K_e:

        if state == "soil":

            tile["state"] = "planted"

            tile["planted_at"] = time.time()

            tile["watered"] = False

            show_message(
                "Benih berhasil ditanam!"
            )

        else:

            show_message(
                "Cangkul petak sebelum menanam."
            )

    # Menyiram
    elif key == pygame.K_q:

        if state == "planted":

            tile["watered"] = True

            show_message(
                "Tanaman berhasil disiram!"
            )

        else:

            show_message(
                "Tidak ada tanaman untuk disiram."
            )

    # Memanen
    elif key == pygame.K_f:

        if state == "planted":

            age = time.time() - tile["planted_at"]

            if age >= 8:

                tile["state"] = "soil"
                tile["watered"] = False

                coins += 10

                show_message(
                    "Panen berhasil! +10 Koin"
                )

            else:

                show_message(
                    "Tanaman belum matang!"
                )

        else:

            show_message(
                "Tidak ada tanaman untuk dipanen."
            )


# =====================================
# GAME LOOP UTAMA
# =====================================

running = True

while running:

    clock.tick(FPS)

    # Membaca input keyboard
    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                running = False

            elif event.key in (
                pygame.K_SPACE,
                pygame.K_e,
                pygame.K_q,
                pygame.K_f
            ):

                handle_action(event.key)

    # Gerakan pemain
    keys = pygame.key.get_pressed()

    dx = (
        int(keys[pygame.K_d] or keys[pygame.K_RIGHT])
        - int(keys[pygame.K_a] or keys[pygame.K_LEFT])
    )

    dy = (
        int(keys[pygame.K_s] or keys[pygame.K_DOWN])
        - int(keys[pygame.K_w] or keys[pygame.K_UP])
    )

    player.x += dx * player_speed
    player.y += dy * player_speed

    # Membatasi pemain di dalam layar
    player.clamp_ip(screen.get_rect())

    # Menggambar latar belakang
    screen.fill((177, 211, 150))

    # Area kebun
    pygame.draw.rect(
        screen,
        (151, 190, 125),
        (20, 115, 190, 420),
        border_radius=14
    )

    screen.blit(
        font.render(
            "AREA KEBUN",
            True,
            DARK_GREEN
        ),
        (42, 140)
    )

    screen.blit(
        small_font.render(
            "Dekati petak lahan",
            True,
            BLACK
        ),
        (36, 180)
    )

    screen.blit(
        small_font.render(
            "untuk berinteraksi.",
            True,
            BLACK
        ),
        (36, 202)
    )

    # Menggambar batas lahan
    pygame.draw.rect(
        screen,
        (110, 150, 91),
        (
            FIELD_X - 8,
            FIELD_Y - 8,
            COLS * TILE_SIZE + 16,
            ROWS * TILE_SIZE + 16
        ),
        border_radius=8
    )

    draw_field()
    draw_player()
    draw_ui()

    # Memperbarui layar
    pygame.display.flip()


# =====================================
# KELUAR DARI GAME
# =====================================

pygame.quit()
sys.exit()

