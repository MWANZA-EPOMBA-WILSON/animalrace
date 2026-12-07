import turtle


class Artefacts:
    def __init__(self, color, shape, position):
        self.artefact = turtle.Turtle()
        if shape.endswith(".gif") and not shape.startswith("img/"):
            shape = f"img/{shape}"
        self.artefact.shape(shape)
        self.artefact.color(color)
        self.artefact.penup()
        self.artefact.goto(position)
        self.position = position

    def get_position(self):
        return self.position

    def hide(self):
        self.artefact.hideturtle()