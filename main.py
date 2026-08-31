import pygame, random, sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 40)

car = pygame.Rect(380, 480, 50, 80)
enemies = []
score = 0
timer = 0
speed = 6

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        car.x -= 7
    if keys[pygame.K_RIGHT]:
        car.x += 7

    car.x = max(210, min(540, car.x))

    timer += 1
    if timer > 45:
        enemies.append(
            pygame.Rect(random.choice([230, 330, 430, 530]), -90, 50, 80)
        )
        timer = 0

    for enemy in enemies[:]:
        enemy.y += speed

        if enemy.top > 600:
            enemies.remove(enemy)
            score += 1

        if car.colliderect(enemy):
            print("GAME OVER! Score:", score)
            pygame.quit()
            sys.exit()

    screen.fill((30, 150, 50))
    pygame.draw.rect(screen, (70,70,70), (200,0,400,600))

    pygame.draw.line(screen, (255,255,255), (300,0), (300,600), 5)
    pygame.draw.line(screen, (255,255,255), (500,0), (500,600), 5)

    pygame.draw.rect(screen, (30,100,255), car)

    for enemy in enemies:
        pygame.draw.rect(screen, (220,40,40), enemy)

    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (20,20))

    pygame.display.flip()
    clock.tick(60)