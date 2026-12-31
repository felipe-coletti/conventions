import random

import pygame

from resources import ASSETS
from settings import BACKGROUND_COLOR, FPS, MAX_FRAME, STEP, TITLE, WINDOW_SIZE
from world import World


class Game:
    '''
    The window and the loop around a world. Without a seed, one is drawn;
    the window's title shows it, so the game can be played again.
    '''

    def __init__(self, seed=None):
        self.seed = random.randrange(2**32) if seed is None else seed
        self.world = World(*WINDOW_SIZE, self.seed)

        self.screen = pygame.display.set_mode(WINDOW_SIZE)
        pygame.display.set_caption(f'{TITLE} - Seed {self.seed}')

        image = pygame.image.load(ASSETS / 'images' / 'placeholder-1x1.png').convert()
        self.sprite = pygame.transform.scale(image, (48, 48))

        self.clock = pygame.time.Clock()
        self.running = True

        # Seconds that passed and the world has not advanced yet.
        self.pending = 0.0

    def run(self):
        '''
        Plays until the player quits.
        '''
        while self.running:
            elapsed = self.clock.tick(FPS) / 1000

            self.handle_events()
            self.advance(elapsed)
            self.draw()

    def handle_events(self):
        '''
        Takes what the player and the system did since the last frame.
        '''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def advance(self, elapsed):
        '''
        Advances the world by the time that passed, in whole steps; what
        is left of a step waits for the next frame.
        '''
        self.pending += min(elapsed, MAX_FRAME)

        while self.pending >= STEP:
            self.world.update(STEP)
            self.pending -= STEP

    def draw(self):
        '''
        Draws the world on the window.
        '''
        self.screen.fill(BACKGROUND_COLOR)
        self.screen.blit(self.sprite, self.sprite.get_rect(center=(round(self.world.x), round(self.world.y))))
        pygame.display.flip()
