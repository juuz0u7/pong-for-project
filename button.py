"""Small reusable image button."""
import pygame


class Button:
    def __init__(self, rect, image, mode):
        self.rect = pygame.Rect(rect)
        self.mode = mode
        image = image.convert_alpha()
        ratio = min(self.rect.width / image.get_width(), self.rect.height / image.get_height())
        size = (max(1, int(image.get_width() * ratio)), max(1, int(image.get_height() * ratio)))
        self.image = pygame.transform.smoothscale(image, size)

    def draw(self, screen):
        color = (225, 225, 225) if self.rect.collidepoint(pygame.mouse.get_pos()) else (255, 255, 255)
        pygame.draw.rect(screen, color, self.rect)
        screen.blit(self.image, self.image.get_rect(center=self.rect.center))

    def clicked(self, event):
        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )
