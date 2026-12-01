"""Pong entry point: input, rendering and audio."""
import pygame

from button import Button
from game import Game
from settings import ROOT, WIDTH, HEIGHT, FPS, BACKGROUND, FOREGROUND


class PongApp:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Pong")
        pygame.display.set_icon(pygame.image.load(str(ROOT / "image" / "ping_pong.ico")))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 42)
        self.game = None
        self.buttons = [
            Button((315, 150, 256, 100), pygame.image.load(str(ROOT / "image" / "vector_image.png")), "single"),
            Button((315, HEIGHT // 2 + 50, 256, 100), pygame.image.load(str(ROOT / "image" / "vector_image2.png")), "multi"),
        ]
        self.sounds = {}
        if pygame.mixer.get_init():
            for name in ("pong", "score", "win", "lose"):
                try:
                    self.sounds[name] = pygame.mixer.Sound(str(ROOT / "music" / (name + ".wav")))
                except (pygame.error, OSError):
                    pass

    def text(self, value, center):
        surface = self.font.render(str(value), True, FOREGROUND)
        self.screen.blit(surface, surface.get_rect(center=center))

    def draw(self):
        self.screen.fill(BACKGROUND)
        game = self.game
        if game is None:
            self.text("Pong", (WIDTH // 2, 95))
            for button in self.buttons:
                button.draw(self.screen)
        elif game.finished:
            self.text("Game over, Press F for restart", (WIDTH // 2, HEIGHT // 2))
            self.text(f"{game.left_score} : {game.right_score}", (WIDTH // 2, HEIGHT // 2 + 50))
        else:
            self.text(game.left_score, (350, 45))
            self.text(game.right_score, (550, 45))
            for paddle in (game.left, game.right):
                pygame.draw.rect(self.screen, FOREGROUND, (paddle.x, paddle.y, paddle.width, paddle.height))
            ball = game.ball
            pygame.draw.ellipse(self.screen, FOREGROUND, (ball.x, ball.y, ball.size, ball.size))
            pygame.draw.line(self.screen, FOREGROUND, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 3)
        pygame.display.flip()

    def run(self):
        running = True
        accumulator = 0.0
        simulation_step = 1000 / FPS
        while running:
            elapsed = self.clock.tick(FPS)
            now = pygame.time.get_ticks()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.game = None
                    elif event.key == pygame.K_f and self.game and self.game.finished:
                        self.game = Game(self.game.mode, now)
                elif self.game is None:
                    for button in self.buttons:
                        if button.clicked(event):
                            self.game = Game(button.mode, now)
                            break
            if not running:
                break

            keys = pygame.key.get_pressed()
            left = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
            right = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])
            accumulator += min(elapsed, 100)
            while accumulator >= simulation_step:
                if self.game:
                    sound = self.game.update(now, left, right)
                    if sound in self.sounds:
                        self.sounds[sound].play()
                accumulator -= simulation_step
            self.draw()


def main():
    pygame.init()
    try:
        PongApp().run()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
