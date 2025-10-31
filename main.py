import pygame
from game.game_engine import GameEngine

# Initialize pygame/Start application
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game loop


def main():
    engine = GameEngine(WIDTH, HEIGHT)
    running = True

    while running:
        SCREEN.fill(BLACK)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if engine.game_over:
                    if event.key == pygame.K_3:
                        engine = GameEngine(WIDTH, HEIGHT)
                        engine.max_score = 2  # Best of 3 means first to 2
                    elif event.key == pygame.K_5:
                        engine = GameEngine(WIDTH, HEIGHT)
                        engine.max_score = 3  # Best of 5 means first to 3
                    elif event.key == pygame.K_7:
                        engine = GameEngine(WIDTH, HEIGHT)
                        engine.max_score = 4  # Best of 7 means first to 4
                    elif event.key == pygame.K_ESCAPE:
                        running = False
                else:
                    # Allow quitting anytime
                    if event.key == pygame.K_ESCAPE:
                        running = False

        if not engine.game_over:
            engine.handle_input()
            engine.update()
            engine.render(SCREEN)
        else:
            engine.render_game_over(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()



if __name__ == "__main__":
    main()
