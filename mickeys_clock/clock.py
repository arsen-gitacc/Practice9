import pygame
import datetime

def get_angles():
    now = datetime.datetime.now()
    # Умножаем на -6, чтобы стрелки шли по часовой стрелке
    min_angle = -now.minute * 6
    sec_angle = -now.second * 6
    return min_angle, sec_angle

def rotate_hand(surf, image, pos, angle):
    rotated_image = pygame.transform.rotate(image, angle)
    new_rect = rotated_image.get_rect(center=image.get_rect(topleft=pos).center)
    surf.blit(rotated_image, new_rect)