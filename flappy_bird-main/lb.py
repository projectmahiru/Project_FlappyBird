import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 1200, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Leaderboard')

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

# Fonts
font = pygame.font.SysFont('Minecraft', 24)
input_font = pygame.font.SysFont('Minecraft', 20)

# Function to render text
def render_text(text, font, color, surface, x, y):
    label = font.render(text, True, color)
    surface.blit(label, (x, y))

# List to store names and scores
leaderboard = []

# Function to add an entry to the leaderboard
def add_to_leaderboard(table, name, score):
    leaderboard.append((table, name, score))
    leaderboard.sort(key=lambda x: x[2], reverse=True)  # Sort by the score (3rd element)

# Input handling
def get_input(prompt):
    input_text = ''
    active = True
    while active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    active = False
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode
        
        screen.fill(BLACK)
        render_text(prompt, font, WHITE, screen, 20, 50)
        render_text(input_text, input_font, YELLOW, screen, 20, 100)
        pygame.display.flip()
        
    return input_text

# Main loop
def main():
    while True:
        screen.fill(BLACK)
        
        # Display leaderboard
        render_text('Leaderboard:', font, WHITE, screen, 20, 20)
        for i, (table, name, score) in enumerate(leaderboard[:10]):  # Display top 10 entries
            render_text(f"{i + 1}. {table} - {name} - {score}", font, WHITE, screen, 20, 60 + i * 30)
        
        # Instructions to add new entry
        render_text("Press 'N' to add a new score.", font, WHITE, screen, 20, HEIGHT - 40)

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_n:  # Press 'N' to input new name and score
                    table = get_input("Enter table number:")
                    name = get_input("Enter name:")
                    score = get_input("Enter score:")
                    try:
                        table = "No." + table
                        score = int(score)
                        add_to_leaderboard(table, name, score)
                    except ValueError:
                        print("Invalid score! Please enter a number.")
        
        pygame.display.flip()
        pygame.time.delay(100)

if __name__ == '__main__':
    main()
