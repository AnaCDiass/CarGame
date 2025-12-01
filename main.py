import pygame
from scripts.cenas import CenaMenu, CenaJogo

pygame.init()
tela = pygame.display.set_mode((500, 600))
clock = pygame.time.Clock()

cena_atual = "MENU"
menu = CenaMenu(tela)
jogo = CenaJogo(tela)

rodando = True
while rodando:

    eventos = pygame.event.get()
    for e in eventos:
        if e.type == pygame.QUIT:
            rodando = False

    if cena_atual == "MENU":
        cena_atual = menu.atualizar(eventos)
        menu.desenhar()

        if cena_atual == "JOGO":
            jogo = CenaJogo(tela)  # reinicia o jogo

    elif cena_atual == "JOGO":
        cena_atual = jogo.atualizar(eventos)
        jogo.desenhar()

    pygame.display.update()
    clock.tick(60)

pygame.quit()
