import pygame
from math import pi, cos, sin, radians
import datetime
from pygame import gfxdraw

WIDTH, HEIGHT = 1920, 1080
center = (WIDTH / 2, HEIGHT / 2)
clock_radius = 220  

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SEOK RYU Clock")
clock = pygame.time.Clock()
FPS = 60

CLOCK = (33,35,57)
BACKGROUND = (217,215,211)
RED = (255, 0, 0)
YELLOW = (196,166,0)

fonts = pygame.font.get_fonts()
print(fonts)


def numbers(number, size, position):
    font = pygame.font.Font("font/calibri-regular.ttf", size)
    text = font.render(number, True, CLOCK)
    text_rect = text.get_rect(center=(position))
    screen.blit(text, text_rect)

def write_text(text, size, position, font_file, text_rotate_degrees=0, align="center"):
    # Nếu là tiếng Việt, dùng font Cyberbit hỗ trợ Unicode
    if any(ord(c) > 127 for c in text):
        font = pygame.font.Font("Cyberbit.ttf", size)
    else:
        font = pygame.font.Font(font_file, size)
    text_surface = font.render(text, True, CLOCK)

    if text_rotate_degrees != 0:
        text_surface = pygame.transform.rotate(text_surface, text_rotate_degrees)

    text_rect = text_surface.get_rect()

    if align == "right":
        text_rect.topright = position
    elif align == 'left':
        text_rect.topleft = position
    else:
        text_rect.center = position
    screen.blit(text_surface, text_rect)


def polar_to_cartesian(r, theta):
    x = r * sin(pi * theta / 180)
    y = r * cos(pi * theta / 180)
    return x + WIDTH / 2, -(y - HEIGHT / 2)


def main():
    run = True
    while run:
        screen.fill(BACKGROUND)
        # Tiêu đề ở trên cùng màn hình, nằm ngoài đồng hồ
        write_text("TODAY'S TIME TABLE", 44, (WIDTH//2, 210), "font/calibri-bold.ttf")
        write_text("CODE BY SAPHOCIT", 28, (WIDTH//2, 250), "font/calibri-bold.ttf")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        # draw circles
        pygame.draw.circle(screen, CLOCK, center, clock_radius - 10, 4)

        outer_radius = clock_radius - 2
        pygame.draw.circle(screen, CLOCK, center, outer_radius, 2)
        gfxdraw.aacircle(screen, int(center[0]), int(center[1]), outer_radius + 1, CLOCK)
        gfxdraw.aacircle(screen, int(center[0]), int(center[1]), outer_radius, CLOCK)
        gfxdraw.aacircle(screen, int(center[0]), int(center[1]), outer_radius - 1, CLOCK)

        # 24h
        for number in range(1, 25):
            numbers(str(number), 22, polar_to_cartesian(clock_radius + 18, number * 15))

        # hour hooks
        for number in range(0, 360, 15):
            width = 2
            if (number % 90) == 0:
                width = 4
            pygame.draw.line(screen, CLOCK, polar_to_cartesian(clock_radius + 5, number), polar_to_cartesian(clock_radius - 12, number), width)

        rb = 15
        thetas = [5*rb, 6*rb, 9*rb, 12*rb-6, 12*rb+6, 15*rb, 18*rb, 20*rb, 21*rb, 22*rb]
        for theta in thetas:
            pygame.draw.line(screen, CLOCK, polar_to_cartesian(clock_radius - 18, theta), polar_to_cartesian(clock_radius - 180, theta), 2)

        # Các nhãn hoạt động quanh đồng hồ
        write_text(u"Ngủ ", 32, (WIDTH / 2 + 60, HEIGHT / 2 - 80), "saphocit/HoonSaemaulundong Regular.ttf")
        write_text(u"Dậy", 20, (WIDTH / 2 + 180, HEIGHT / 2 - 30), "saphocit/HoonSaemaulundong Regular.ttf", 8, 'right')
        write_text(u"Làm việc nhà", 20, (WIDTH / 2 + 170, HEIGHT / 2 + 30), "saphocit/HoonSaemaulundong Regular.ttf", 360-23, 'right')
        write_text(u"Code", 20, (WIDTH / 2 + 80, HEIGHT / 2 + 100), "saphocit/HoonSaemaulundong Regular.ttf", 360-65, 'right')
        write_text(u"Ăn trưa", 20, (WIDTH / 2 + 20, HEIGHT / 2 + 130), "saphocit/HoonSaemaulundong Regular.ttf", 360-90, 'right')
        write_text(u"Ngủ", 20, (WIDTH / 2 - 40, HEIGHT / 2 + 105), "saphocit/HoonSaemaulundong Regular.ttf", 65, 'right')
        write_text(u"Game", 20, (WIDTH / 2 - 120, HEIGHT / 2 + 50), "saphocit/HoonSaemaulundong Regular.ttf", 10, 'right')
        write_text(u"Ăn tối", 20, (WIDTH / 2 - 85, HEIGHT / 2 - 53), "saphocit/HoonSaemaulundong Regular.ttf", 360-15, 'right')
        write_text(u"code", 20, (WIDTH / 2 - 115, HEIGHT / 2 - 120), "saphocit/HoonSaemaulundong Regular.ttf", 360-25, 'right')
        write_text(u"Game", 20, (WIDTH / 2 - 70, HEIGHT / 2 - 160), "saphocit/HoonSaemaulundong Regular.ttf", 360-50, 'right')

        # Kim đồng hồ
        current_time = datetime.datetime.now()
        second = current_time.second
        minute = current_time.minute
        hour = current_time.hour

        r = 70
        theta = (hour + minute / 60 + second / 3600) * (360 / 24)
        pygame.draw.line(screen, CLOCK, center, polar_to_cartesian(r, theta), 8)

        r = 140
        theta = (minute + second / 60) * (360 / 60)
        pygame.draw.line(screen, CLOCK, center, polar_to_cartesian(r, theta), 6)

        r = 170
        theta = second * (360 / 60)
        pygame.draw.line(screen, YELLOW, center, polar_to_cartesian(r, theta), 3)
        pygame.draw.line(screen, YELLOW, center, polar_to_cartesian(40, (theta + 180) % 360), 3)

        # play button
        gfxdraw.filled_circle(screen, int(center[0]), int(center[1]), 44, YELLOW)
        pygame.draw.circle(screen, CLOCK, center, 43, 2)
        write_text("PLAY", 24, (WIDTH/2, HEIGHT/2 + 2), "font/calibri-bold.ttf")
        pygame.display.update()
        clock.tick(FPS)

    pygame.quit()

main()