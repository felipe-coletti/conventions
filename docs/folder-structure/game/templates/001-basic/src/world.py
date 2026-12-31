'''
The rules of the game. Nothing here knows the window, the keyboard or the
clock, so the same seed and the same steps always give the same world.
'''

import random


# Pixels per second.
SPEED = 120


class World:
    '''
    A placeholder to replace: a point that wanders within the world.
    '''

    def __init__(self, width, height, seed):
        self.width = width
        self.height = height

        # Every draw of the world comes from here, never from the random
        # module itself.
        self.generator = random.Random(seed)
        self.x = width / 2
        self.y = height / 2

    def update(self, elapsed):
        '''
        Advances the world by elapsed seconds.
        '''
        reach = SPEED * elapsed
        self.x = max(0, min(self.width, self.x + self.generator.uniform(-reach, reach)))
        self.y = max(0, min(self.height, self.y + self.generator.uniform(-reach, reach)))
