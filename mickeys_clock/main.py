import pygame
import sys
from clock import get_angles, rotate_hand

# Настройки окна
pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mickey's Clock")
clock = pygame.time.Clock()

# --- НАСТРОЙКИ МАСШТАБА (Меняй эти цифры, если руки не подходят) ---
HAND_WIDTH = 600   # Ширина руки
HAND_HEIGHT = 600  # Высота руки
CENTER_X = 400     # Центр по горизонтали (плечи Микки)
CENTER_Y = 400     # Центр по вертикали

# Загрузка изображений
try:
    # Загружаем фон и подгоняем под размер окна
    bg = pygame.image.load('mickeys_clock/images/body.png').convert()
    bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

    # Загружаем руки и сразу меняем им размер
    right_raw = pygame.image.load('mickeys_clock/images/right_hand.png').convert_alpha()
    left_raw = pygame.image.load('mickeys_clock/images/left_hand.png').convert_alpha()
    
    hand_right = pygame.transform.scale(right_raw, (HAND_WIDTH, HAND_HEIGHT))
    hand_left = pygame.transform.scale(left_raw, (HAND_WIDTH, HAND_HEIGHT))

except pygame.error as e:
    print(f"Ошибка: проверь файлы в папке images! {e}")
    sys.exit()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 1. Рисуем фон
    screen.blit(bg, (0, 0))

    # 2. Получаем время
    min_angle, sec_angle = get_angles()

    # 3. Рисуем руки (они будут вращаться вокруг точки CENTER_X, CENTER_Y)
    # Минутная рука
    pos_r = (CENTER_X - hand_right.get_width() // 2, CENTER_Y - hand_right.get_height() // 2)
    rotate_hand(screen, hand_right, pos_r, min_angle)

    # Секундная рука
    pos_l = (CENTER_X - hand_left.get_width() // 2, CENTER_Y - hand_left.get_height() // 2)
    rotate_hand(screen, hand_left, pos_l, sec_angle)

    pygame.display.flip()
    clock.tick(60)