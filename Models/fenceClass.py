from Models.artefact import Artefacts

class Fence(Artefacts):
    def __init__(self, position, color="red", shape="img/fence.gif", slow_factor=0.5, min_speed=0.2):
        super().__init__(color, shape, position)
        self.slow_factor = slow_factor
        self.min_speed = min_speed

    def apply_slowdown(self, animal):
        animal.speed = max(self.min_speed, animal.speed * self.slow_factor)