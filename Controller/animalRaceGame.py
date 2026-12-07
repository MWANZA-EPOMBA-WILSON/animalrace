#Import all the files, be careful here there will be a lot of errors
from Models.animalClass import Monkey
from Models.animalClass import Dog
from Models.animalClass import Rabbit
from Models.animalClass import TurtleRacer
from Models.fenceClass import Fence
from Models.foodClass import Lettuce
from Models.foodClass import Banana
from Models.foodClass import Bone
from Models.foodClass import Carrot
from Models.raceTrackClass import RaceTrack
import random


class AnimalRaceGame:
    def __init__(self):
        self.track = RaceTrack(1000, 420)
        self.finish_line = 450
        self.lanes = [157, 52, -52, -157]

    def create_animals(self):
        monkey = Monkey((-450, self.lanes[0]))
        dog = Dog((-450, self.lanes[1]))
        turtle_racer = TurtleRacer((-450, self.lanes[2]))
        rabbit = Rabbit((-450, self.lanes[3]))
        return monkey, dog, turtle_racer, rabbit

    def create_food_items(self, num_items):
        starting_line = -(self.track.width // 2) + 50
        finish_line = (self.track.width // 2) - 50
        food_classes = [Bone, Lettuce, Banana, Carrot]
        foods = [
            random.choice(food_classes)((random.randint(starting_line, finish_line), random.choice(self.lanes)))
            for _ in range(num_items)
        ]
        foods.append(Carrot((random.randint(starting_line, finish_line), random.choice(self.lanes))))
        return foods

    def create_fences(self, num_fences, lanes=None):
        starting_line = -(self.track.width // 2) + 50
        finish_line = (self.track.width // 2) - 50
        fences = []
        for _ in range(num_fences):
            x = random.randint(starting_line, finish_line)
            y = random.choice(self.lanes)
            fences.append(Fence((x, y)))
        return fences