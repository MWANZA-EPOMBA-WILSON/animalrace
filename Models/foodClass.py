from Models.artefact import Artefacts


class Food(Artefacts):
  def __init__(self, color, shape, position):
        super().__init__(color, shape, position)
        self.food = self.artefact

class Bone(Food):
    def __init__(self, position):
        super().__init__("brown", "img/bone.gif", position)

class Lettuce(Food):
    def __init__(self, position):
        super().__init__("purple", "img/lettuce.gif", position)

class Banana(Food):
    def __init__(self, position):
        super().__init__("orange", "img/banana.gif", position)
class Carrot(Food):
    def __init__(self, position):
        super().__init__("orange", "img/carrot.gif", position)
