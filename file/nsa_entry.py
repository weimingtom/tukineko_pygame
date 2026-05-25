"""NsaEntry - NSA archive entry."""


class NsaEntry:
    def __init__(self, name, offset, compress_length, type_, length):
        self.name = name
        self.offset = offset
        self.compressLength = length
        self.type = type_
        self.length = length

    def length_(self):
        return self.length

    def __repr__(self):
        type_str = {2: "lzss", 1: "spb"}.get(self.type, "raw")
        return (f"NsaEntry name:{self.name},offset:{self.offset},"
                f"compress length:{self.compressLength},type:{type_str},length:{self.length}")
