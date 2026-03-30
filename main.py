import pygame
import sys
from pygame.time import Clock
from constants import *
from logger import log_state, log_event
from player import *
from asteroid import *
from asteroidfield import *
from circleshape import CircleShape
from shot import Shot

font = pygame.font.Font("PressStart2P.ttf", 60)


def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    bg = pygame.image.load("space_bg.png")
    bg = bg.convert()
    
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    Clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Shot.containers = (shots, drawable, updatable)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    

    while True:
        log_state()
        screen.blit(bg, (0, 0))
        
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                game_over_sound = pygame.mixer.Sound("alphix-game-over-417465.wav")
                game_over_sound.play()
                print("Game over!")
                text = font.render("GAME OVER", True, (255, 0, 0))
                screen.blit(text, (360, 350))
                pygame.display.flip()
                pygame.time.delay(3000)
                sys.exit()


            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()


        for object in drawable:
            object.draw(screen)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        dt = Clock.tick(60) / 1000
        

if __name__ == "__main__":
    main()
