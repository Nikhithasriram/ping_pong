import pygame
from .paddle import Paddle
from .ball import Ball

# Game Engine

WHITE = (255, 255, 255)
pygame.mixer.init()
class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.game_over = False
        self.max_score = 5

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        self.snd_hit = pygame.mixer.Sound("game/pong_hit.wav")
        self.snd_score = pygame.mixer.Sound("game/score.wav")

        # Optional: Adjust volumes (0.0 - 1.0)
        self.snd_hit.set_volume(0.5)
        self.snd_score.set_volume(0.7)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        if self.game_over:
            return

        # Move the ball
        self.ball.move()

        # --- Paddle Collision ---
        ball_rect = self.ball.rect()
        player_rect = self.player.rect()
        ai_rect = self.ai.rect()

        if ball_rect.colliderect(player_rect):
            self.ball.x = player_rect.right
            self.ball.velocity_x = abs(self.ball.velocity_x)
            self.snd_hit.play()  # 🎧 play hit sound

        elif ball_rect.colliderect(ai_rect):
            self.ball.x = ai_rect.left - self.ball.width
            self.ball.velocity_x = -abs(self.ball.velocity_x)
            self.snd_hit.play()  # 🎧 play hit sound

        # --- Wall Bounce ---
        if self.ball.y <= 0 or self.ball.y + self.ball.height >= self.height:
            self.ball.velocity_y *= -1
            self.snd_hit.play()  # 🎧 reuse same hit sound for wall bounce

        # --- Scoring ---
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
            self.snd_score.play(maxtime=1000)  # 🎵 scoring sound
        elif self.ball.x + self.ball.width >= self.width:
            self.player_score += 1
            self.ball.reset()
            self.snd_score.play(maxtime=1000)  # 🎵 scoring sound

        # --- Check for Game Over ---
        if self.player_score >= self.max_score or self.ai_score >= self.max_score:
            self.game_over = True

        # --- AI tracking ---
        self.ai.auto_track(self.ball, self.height)


    def render(self, screen):
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw score
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

    def render_game_over(self, screen):
        screen.fill((0, 0, 0))
        title = self.font.render("GAME OVER", True, (255, 255, 255))
        winner = "Player" if self.player_score > self.ai_score else "AI"
        winner_text = self.font.render(f"{winner} Wins!", True, (255, 255, 255))
        score_text = self.font.render(
            f"Final Score: Player {self.player_score} - AI {self.ai_score}", True, (255, 255, 255)
        )
        options_text = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit",
        ]

        screen.blit(title, (self.width // 2 - 100, self.height // 2 - 130))
        screen.blit(winner_text, (self.width // 2 - 90, self.height // 2 - 80))
        screen.blit(score_text, (self.width // 2 - 150, self.height // 2 - 30))

        for i, line in enumerate(options_text):
            text_surface = self.font.render(line, True, (200, 200, 200))
            screen.blit(text_surface, (self.width // 2 - 160, self.height // 2 + 40 + (i * 40)))

        pygame.display.flip()

