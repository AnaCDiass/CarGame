import pygame
from scripts.jogador import Jogador
from scripts.obstaculo import Obstaculo

class CenaMenu:
    def __init__(self, tela):
        self.tela = tela
        self.font = pygame.font.SysFont(None, 60)
        self.btn_font = pygame.font.SysFont(None, 40)
        self.botao = pygame.Rect(150, 300, 200, 60)

    def atualizar(self, eventos):
        for e in eventos:
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                if self.botao.collidepoint(e.pos):
                    return "JOGO"
        return "MENU"

    def desenhar(self):
        self.tela.fill((30, 30, 30))
        titulo = self.font.render("Jogo de Carro", True, (255, 255, 255))
        self.tela.blit(titulo, (120, 150))

        pygame.draw.rect(self.tela, (200, 200, 200), self.botao, border_radius=10)
        texto = self.btn_font.render("Iniciar", True, (0, 0, 0))
        self.tela.blit(texto, (self.botao.x + 60, self.botao.y + 10))


class CenaJogo:
    def __init__(self, tela):
        self.tela = tela
        self.font = pygame.font.SysFont(None, 40)

        self.fundo = pygame.image.load("assets/fundo_estrada.png").convert_alpha()
        self.fundo = pygame.transform.scale(self.fundo, (500, 600))

        self.jogador = Jogador()
        self.obstaculos = [Obstaculo() for _ in range(3)]
        self.pontos = 0

        self.vel_bonus = 0
        self.vel_max = 6  # limite máximo de velocidade extra

    def atualizar(self, eventos):
        teclas = pygame.key.get_pressed()
        self.jogador.mover(teclas)

        # aumenta a velocidade gradativamente, com limite
        self.vel_bonus = min(self.pontos * 0.2, self.vel_max)

        for obs in self.obstaculos:
            if obs.mover(self.vel_bonus):
                self.pontos += 1

            # colisão justa: diminui a hitbox do obstáculo e do jogador
            jogador_hitbox = self.jogador.rect.inflate(-10, -10)
            obst_hitbox = obs.rect.inflate(-10, -10)
            if jogador_hitbox.colliderect(obst_hitbox):
                return "MENU"

        return "JOGO"

    def desenhar(self):
        self.tela.blit(self.fundo, (0, 0))

        self.jogador.desenhar(self.tela)

        for obs in self.obstaculos:
            obs.desenhar(self.tela)

        txt = self.font.render(f"Pontos: {self.pontos}", True, (255, 255, 255))
        self.tela.blit(txt, (10, 10))
