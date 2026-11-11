import sys
import circleshape
import pygame
from constants import *
from logger import log_state, log_event
from player import *
from asteroidfield import *
from asteroid import *
from shot import *

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt=0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player=Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers=(shots, drawable, updatable)
    astr=AsteroidField()
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt = clock.tick(60) / 1000
        for thing in drawable:
            thing.draw(screen)
        updatable.update(dt)
        for thing in asteroids:
            if player.collides_with(thing):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for x in shots:
                if thing.collides_with(x):
                    log_event("asteroid_shot")
                    thing.split()
                    x.kill()
        pygame.display.flip()

if __name__ == "__main__":
    main()
