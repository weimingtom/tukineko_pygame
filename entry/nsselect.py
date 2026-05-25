"""NsSelect - Selection item."""


class NsSelect:
    def __init__(self, message, label, y, height, subrutine, selected=False):
        self.message = message
        self.label = label
        self.y = y
        self.height = height
        self.subrutine = subrutine
        self.selected = selected
