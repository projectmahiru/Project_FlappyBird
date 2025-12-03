import pygame
from pygame.locals import *
import subprocess

pygame.init()
pygame.font.init()
pygame.mixer.init()

# Ukuran Layar dan Judul
screen_width = 768
screen_height = 864
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Flappy Chick')

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

# Load images
bg = pygame.image.load('img/sky.png')

# Font
title_font = pygame.font.SysFont('Minecraft', 100)
font = pygame.font.SysFont('Minecraft', 60)

# Button properties
button_width = 300
button_height = 100
button_gap = 50

# Button positions
button_x = (screen_width - button_width) // 2
button_y1 = (screen_height - (0 * button_height + 1 * button_gap)) // 2
button_y2 = button_y1 + button_height + button_gap
button_y3 = button_y2 + button_height + button_gap

# Button code
running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        elif event.type == KEYDOWN and event.key == K_z:
            running = False
        elif event.type == MOUSEBUTTONDOWN: 
            # Check if any button is clicked
            mouse_x, mouse_y = event.pos
            if button_x < mouse_x < button_x + button_width:
                if button_y1 < mouse_y < button_y1 + button_height:
                    subprocess.Popen(["python", "flappy.py"])
                elif button_y2 < mouse_y < button_y2 + button_height:
                    subprocess.Popen(["python", "flappy2.py"])
                elif button_y3 < mouse_y < button_y3 + button_height:
                    subprocess.Popen(["python", "flappy3.py"])

    # Background
    screen.blit(bg, (0, 0))

    # Judul
    title_surface = title_font.render("Flappy Chick", True, white)
    title_rect = title_surface.get_rect(center=(screen_width // 2, 180))
    screen.blit(title_surface, title_rect)

    # Draw Button
    pygame.draw.rect(screen, white, (button_x, button_y1, button_width, button_height))
    text_surface1 = font.render("LEVEL 1", True, black)
    text_rect1 = text_surface1.get_rect(center=(button_x + button_width // 2, button_y1 + button_height // 2))
    screen.blit(text_surface1, text_rect1)

    pygame.draw.rect(screen, white, (button_x, button_y2, button_width, button_height))
    text_surface2 = font.render("LEVEL 2", True, black)
    text_rect2 = text_surface2.get_rect(center=(button_x + button_width // 2, button_y2 + button_height // 2))
    screen.blit(text_surface2, text_rect2)

    pygame.draw.rect(screen, white, (button_x, button_y3, button_width, button_height))
    text_surface3 = font.render("LEVEL 3", True, black)
    text_rect3 = text_surface3.get_rect(center=(button_x + button_width // 2, button_y3 + button_height // 2))
    screen.blit(text_surface3, text_rect3)


    pygame.display.update()


pygame.quit()
