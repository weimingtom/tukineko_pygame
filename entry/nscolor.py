"""NsColor - ARGB color representation."""


class NsColor:
    white = None  # initialized after class definition
    black = None

    def __init__(self, r_or_rgb, g=None, b=None, a=255):
        if g is None and b is None:
            # Single uint RGB value
            rgb = r_or_rgb
            self.value = 0xFF000000 | rgb
        else:
            # R, G, B[, A] values
            self.value = ((a & 0xFF) << 24) | ((r_or_rgb & 0xFF) << 16) | ((g & 0xFF) << 8) | ((b & 0xFF) << 0)

    def get_rgb(self):
        return self.value

    def get_r(self):
        return (self.value >> 16) & 0xFF

    def get_g(self):
        return (self.value >> 8) & 0xFF

    def get_b(self):
        return self.value & 0xFF

    def get_a(self):
        return (self.value >> 24) & 0xFF

    def to_tuple(self):
        """Return (R, G, B) tuple for pygame."""
        return (self.get_r(), self.get_g(), self.get_b())

    def to_tuple_alpha(self):
        """Return (R, G, B, A) tuple for pygame."""
        return (self.get_r(), self.get_g(), self.get_b(), self.get_a())


NsColor.white = NsColor(255, 255, 255)
NsColor.black = NsColor(0, 0, 0)
