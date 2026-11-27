import pygame

#Screen variables
SCR_WIDTH = 500
SCR_HEIGHT = 500
GAME_FPS = 60

#Initialise game screen
pygame.init()
screen = pygame.display.set_mode((SCR_WIDTH, SCR_HEIGHT))
pygame.display.set_caption("Invaders")
clock = pygame.time.Clock()

#Initialise player
playerShip = pygame.Rect(0, 0, 35, 30)
playerShip.midbottom = (SCR_WIDTH // 2, SCR_HEIGHT - 30)
playerPos = float(playerShip.x)
playerSpeed = 300

#Variables for whether the game is running and how long since last frame in seconds
running = True
elapsed = 0.0

while running:
    #Check if game has been quit
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #Check keys pressed and set movement direction
    inputs = pygame.key.get_pressed()
    moveDirection = 0
    if inputs[pygame.K_LEFT] or inputs[pygame.K_a]:
        moveDirection -= 1
    if inputs[pygame.K_RIGHT] or inputs[pygame.K_d]:
        moveDirection += 1

    #Move player according to movement direction
    playerPos += moveDirection * playerSpeed * elapsed
    playerPos = max(0, min(playerPos, SCR_WIDTH - playerShip.width))
    playerShip.x = round(playerPos)

    #Update screen and set FPS
    screen.fill((120, 120, 120))
    pygame.draw.rect(screen, (112, 208, 56), playerShip)
    pygame.display.flip()
    elapsed = clock.tick(GAME_FPS) / 1000

pygame.quit()