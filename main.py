import pygame

pygame.init()

window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("NINJAPY")

img_menu = pygame.image.load("./assets/summer6.2.png")

pygame.mixer.music.load("./assets/menu.mp3.wav")
pygame.mixer.music.play(-1)

# FONTES
fonte = pygame.font.Font(None, 130)
t_font = pygame.font.SysFont("consolas", 50, bold=True)

# TÍTULO
titulo = fonte.render("Ninjapy", True, (255, 163, 0))

running = True
option = 0

while running:

    # CORES DO MENU
    if option == 0:
        color_play = (255, 0, 0)
        color_out = (255, 255, 255)
    else:
        color_play = (255, 255, 255)
        color_out = (255, 0, 0)

    # TEXTOS
    play = t_font.render("ENTER - Jogar", True, color_play)
    sair = t_font.render("ESC - Sair", True, color_out)

    # EVENTOS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                option = 1
            if event.key == pygame.K_UP:
                option = 0
            if event.key == pygame.K_ESCAPE:
                running = False

    # DESENHO
    window.blit(img_menu, (0, 0))

    titulo_rect = titulo.get_rect(center=(400, 120))
    window.blit(titulo, titulo_rect)

    window.blit(play, (220, 250))
    window.blit(sair, (270, 350))

    pygame.display.flip()

pygame.quit()