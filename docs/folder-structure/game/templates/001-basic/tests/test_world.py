import unittest

from settings import STEP
from world import World


def path(seed, steps=600):
    world = World(100, 100, seed)
    points = []

    for _ in range(steps):
        world.update(STEP)
        points.append((world.x, world.y))

    return points


class WorldTest(unittest.TestCase):
    def test_a_seed_always_gives_the_same_world(self):
        self.assertEqual(path(1), path(1))
        self.assertNotEqual(path(1), path(2))

    def test_the_point_stays_in_the_world(self):
        world = World(4, 4, seed=1)

        for _ in range(600):
            world.update(STEP)
            self.assertTrue(0 <= world.x <= 4 and 0 <= world.y <= 4)
