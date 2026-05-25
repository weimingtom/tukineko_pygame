"""NsText - Text buffer for visual novel display."""
from .nscolor import NsColor


class NsText:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.mess = [""] * height
        self.color = [NsColor.white for _ in range(height)]
        self.attr = [False] * height
        self.cur_x = 0
        self.cur_y = 0

    def cls(self):
        self.cur_x = 0
        self.cur_y = 0
        for i in range(self.height):
            self.mess[i] = ""
            self.color[i] = NsColor.white
            self.attr[i] = False

    def clear_y(self):
        pass

    def get_y(self):
        return self.cur_y

    def get_mess(self, k):
        if 0 <= k < self.height:
            return self.mess[k]
        return None

    def get_color(self, k):
        if 0 <= k < self.height:
            return self.color[k]
        return NsColor.white

    def get_attr(self, k):
        if 0 <= k < self.height:
            return self.attr[k]
        return True

    def set_attr(self, k, v):
        if 0 <= k < self.height:
            self.attr[k] = v

    def set_size(self, w, h):
        self.width = w
        if h > self.height:
            self.mess.extend([""] * (h - self.height))
            self.color.extend([NsColor.white] * (h - self.height))
            self.attr.extend([False] * (h - self.height))
            self.height = h
