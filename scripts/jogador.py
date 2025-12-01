import pygame

class Jogador:
    def __init__(self):
        img = pygame.image.load("assets/carro.png").convert_alpha()
        desired_w = 60
        scale = desired_w / img.get_width()
        new_size = (int(img.get_width() * scale), int(img.get_height() * scale))
        self.img = pygame.transform.scale(img, new_size)

        self.rect = self.img.get_rect(center=(250, 500))
        self.vel = 4  # velocidade do carro

    def mover(self, teclas):
        if teclas[pygame.K_LEFT]:
            self.rect.x -= self.vel
        if teclas[pygame.K_RIGHT]:
            self.rect.x += self.vel

        # limites da estrada
        estrada_x = 120
        estrada_largura = 260
        min_x = estrada_x + 10
        max_x = estrada_x + estrada_largura - self.rect.width - 10
        self.rect.x = max(min_x, min(self.rect.x, max_x))

    def desenhar(self, tela):
        tela.blit(self.img, self.rect)
