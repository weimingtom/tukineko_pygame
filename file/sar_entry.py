"""SarEntry - SAR archive entry."""


class SarEntry:
    def __init__(self, name, offset, length):
        self.name = name
        self.offset = offset
        self.length = length

    def length_(self):
        return self.length

    def __repr__(self):
        return f"SarEntry name:{self.name},offset:{self.offset},length:{self.length}"
