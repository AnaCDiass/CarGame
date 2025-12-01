# tools/gera_fundo.py
import os
import pygame
import random

pygame.init()
pygame.display.set_mode((1, 1))  # janela minúscula só pra habilitar o vídeo

def gera_fundo(path, width=500, height=600, lanes=3):
    pygame.init()
    surf = pygame.Surface((width, height)).convert_alpha()

    # cores
    GRAMA = (95, 170, 60)
    ASFALTO = (60, 60, 60)
    ACOSTAMENTO = (120, 120, 120)
    FAIXA = (255, 255, 255)
    TRONCO = (90, 60, 30)
    FOLHAS = (34, 120, 30)
    SOMBRA = (0, 0, 0, 40)

    # fundo de grama
    surf.fill(GRAMA)

    # estrada centrada (mesma lógica que o jogo usa)
    road_w = int(width * 0.6)    # 60% da largura
    road_x = (width - road_w) // 2
    road_rect = pygame.Rect(road_x, 0, road_w, height)
    pygame.draw.rect(surf, ASFALTO, road_rect)

    # acostamentos
    ac_w = int(road_w * 0.06)
    pygame.draw.rect(surf, ACOSTAMENTO, pygame.Rect(road_x, 0, ac_w, height))
    pygame.draw.rect(surf, ACOSTAMENTO, pygame.Rect(road_x + road_w - ac_w, 0, ac_w, height))

    # linhas das faixas (tracejado)
    lane_w = road_w // lanes
    dash_h = 30
    dash_gap = 20
    cx = road_x + lane_w
    while cx < road_x + road_w:
        y = 0
        while y < height:
            dash_rect = pygame.Rect(cx - 2, y + 10, 4, dash_h)
            pygame.draw.rect(surf, FAIXA, dash_rect)
            y += dash_h + dash_gap
        cx += lane_w

    # linha central dupla
    center_x = road_x + road_w // 2
    y = 0
    offset = 10
    while y < height:
        pygame.draw.rect(surf, FAIXA, pygame.Rect(center_x - 12, y + 10, 6, dash_h))
        pygame.draw.rect(surf, FAIXA, pygame.Rect(center_x + 6, y + 10, 6, dash_h))
        y += dash_h + dash_gap

    # pequenas sombras nas laterais
    shade = pygame.Surface((ac_w, height), pygame.SRCALPHA)
    shade.fill(SOMBRA)
    surf.blit(shade, (road_x, 0))
    surf.blit(shade, (road_x + road_w - ac_w, 0))

    # desenha árvores programaticamente sobre a grama, fora da estrada
    # cria algumas posições aleatórias à esquerda e direita da estrada
    tree_count = 10
    for _ in range(tree_count):
        side = random.choice(["left", "right"])
        if side == "left":
            tx = random.randint(10, road_x - 30)
        else:
            tx = random.randint(road_x + road_w + 10, width - 40)
        ty = random.randint(80, height - 100)

        # tronco
        trunk_w, trunk_h = 8, 20
        pygame.draw.rect(surf, TRONCO, pygame.Rect(tx, ty, trunk_w, trunk_h))

        # folhas (3 círculos empilhados)
        fol_x = tx + trunk_w // 2
        pygame.draw.circle(surf, FOLHAS, (fol_x, ty - 10), 18)
        pygame.draw.circle(surf, FOLHAS, (fol_x - 8, ty - 2), 14)
        pygame.draw.circle(surf, FOLHAS, (fol_x + 8, ty - 2), 14)

    # garante pasta assets
    dirname = os.path.dirname(path)
    if dirname and not os.path.exists(dirname):
        os.makedirs(dirname)

    pygame.image.save(surf, path)
    pygame.quit()
    print(f'Fundo salvo em: {path}')

if __name__ == '__main__':
    gera_fundo("assets/fundo_estrada.png", width=500, height=600, lanes=3)
