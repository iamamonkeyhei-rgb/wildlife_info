#wildlife information

import pygame
pygame.init()

width,height = 500,500

display = pygame.display.set_mode((width,height))
pygame.display.set_caption("Wildlife Information Display")

background = pygame.transform.scale(pygame.image.load("background.png").convert(),(width,height))

wildlife = pygame.transform.scale(pygame.image.load("tiger.png").convert_alpha(),(220,220))

wildlife_rect = wildlife.get_rect(center=(width//2,height//2 -30))

hfont = pygame.font.Font(None,42)
ffont = pygame.font.Font(None,28)

htext = hfont.render("Wildlife Spotlight: Tiger",True,pygame.Color("black"))

h_rect = htext.get_rect(center=(width//2,45))

ftext = ffont.render("Tigers are powerful wild cats.",True,pygame.Color("black"))

frect = ftext.get_rect(center=(width//2,420))

def game_loop():
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running == False

        display.blit(background,(0,0))
        display.blit(wildlife,wildlife_rect)
        display.blit(htext,h_rect)
        display.blit(ftext,frect)

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()

if __name__ == "__main__":
    game_loop()