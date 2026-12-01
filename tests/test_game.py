import unittest

from game import Game, Paddle
from settings import HEIGHT, WIDTH, WIN_SCORE


class GameTests(unittest.TestCase):
    def test_paddle_bounds(self):
        paddle = Paddle(10)
        paddle.move(-1000)
        self.assertEqual(paddle.y, 0)
        paddle.move(1000)
        self.assertEqual(paddle.y, HEIGHT - paddle.height)

    def test_serve_delay(self):
        game = Game("multi", 0)
        position = (game.ball.x, game.ball.y)
        game.update(999)
        self.assertEqual((game.ball.x, game.ball.y), position)

    def test_wall_bounce(self):
        game = Game("multi", 0)
        game.ball.y = 1
        game.ball.dy = -8
        game.update(1000)
        self.assertEqual(game.ball.y, 0)
        self.assertGreater(game.ball.dy, 0)

    def test_paddle_collision(self):
        game = Game("multi", 0)
        game.ball.x = game.left.x + game.left.width + 2
        game.ball.y = game.left.y + 20
        game.ball.dx = -8
        game.ball.dy = 0
        self.assertEqual(game.update(1000), "pong")
        self.assertGreater(game.ball.dx, 0)

    def test_score_and_game_over(self):
        game = Game("multi", 0)
        game.left_score = WIN_SCORE - 1
        game.ball.x = WIDTH - 1
        game.ball.dx = 8
        self.assertEqual(game.update(1000), "win")
        self.assertTrue(game.finished)
        self.assertEqual(game.left_score, WIN_SCORE)
        self.assertIsNone(game.update(2000))

    def test_new_match(self):
        game = Game("single", 0)
        game.left_score = 5
        fresh = Game(game.mode, 2000)
        self.assertEqual(fresh.left_score, 0)
        self.assertEqual(fresh.serve_at, 3000)


if __name__ == "__main__":
    unittest.main()
