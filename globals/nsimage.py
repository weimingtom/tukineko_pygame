"""NsImage - Named image cache entry."""


class NsImage:
    def __init__(self, name):
        self.name = name
        self.image = None

    def set_image(self, image):
        self.image = image

    def get_image(self):
        return self.image

    def __eq__(self, other):
        if isinstance(other, NsImage):
            return self.name == other.name
        return False

    def __hash__(self):
        return hash(self.name)
