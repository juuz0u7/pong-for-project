"""Game state and physics, independent of the display and audio."""
from dataclasses import dataclass
import random

from settings import WIDTH, HEIGHT, WIN_SCORE, SERVE_DELAY, PADDLE_SPEED, BOT_SPEED


@dataclass
class Paddle:
    x: int
    y: int = HEIGHT // 2 - 50
    width: int = 10
    height: int = 100

    def move(self, delta):
        self.y = max(0, min(HEIGHT - self.height, self.y + delta))


@dataclass
class Ball:
    x: int = WIDTH // 2 - 10
    y: int = HEIGHT // 2 - 10
    size: int = 20
    dx: int = -5
    dy: int = 5

    def reset(self):
        self.x, self.y = WIDTH // 2 - 10, HEIGHT // 2 - 10
        self.dx = random.choice((-1, 1)) * random.randint(7, 9)
        self.dy = random.choice((-1, 1)) * random.randint(7, 9)

    def overlaps(self, paddle):
        return (
            self.x < paddle.x + paddle.width
            and self.x + self.size > paddle.x
            and self.y < paddle.y + paddle.height
            and self.y + self.size > paddle.y
        )


class Game:
    def __init__(self, mode, now):
        self.mode = mode
        self.left = Paddle(10)
        self.right = Paddle(WIDTH - 20)
        self.ball = Ball()
        self.ball.reset()
        self.left_score = self.right_score = 0
        self.serve_at = now + SERVE_DELAY
        self.finished = False

    def update(self, now, left_direction=0, right_direction=0):
        """Advance one fixed simulation step; return an optional sound event."""
        if self.finished:
            return None

        self.left.move(left_direction * PADDLE_SPEED)
        if self.mode == "single":
            if self.ball.dx > 0 and self.ball.x + self.ball.size / 2 > WIDTH / 2:
                if self.ball.y >= self.right.y + self.right.height:
                    self.right.move(BOT_SPEED)
                elif self.ball.y + self.ball.size <= self.right.y:
                    self.right.move(-BOT_SPEED)
        else:
            self.right.move(right_direction * PADDLE_SPEED)

        if now < self.serve_at:
            return None

        ball = self.ball
        ball.x += ball.dx
        ball.y += ball.dy
        if ball.y <= 0:
            ball.y = 0
            ball.dy = abs(ball.dy)
        elif ball.y + ball.size >= HEIGHT:
            ball.y = HEIGHT - ball.size
            ball.dy = -abs(ball.dy)

        if ball.dx < 0 and ball.overlaps(self.left):
            ball.x = self.left.x + self.left.width
            ball.dx = abs(ball.dx)
            return "pong"
        if ball.dx > 0 and ball.overlaps(self.right):
            ball.x = self.right.x - ball.size
            ball.dx = -abs(ball.dx)
            return "pong"

        if ball.x + ball.size <= 0:
            self.right_score += 1
        elif ball.x >= WIDTH:
            self.left_score += 1
        else:
            return None

        self.finished = max(self.left_score, self.right_score) >= WIN_SCORE
        ball.reset()
        self.serve_at = now + SERVE_DELAY
        if self.finished:
            return "win" if self.left_score >= WIN_SCORE else "lose"
        return "score"
