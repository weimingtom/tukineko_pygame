"""SarFile - SAR archive reader."""


import os
from .sar_entry import SarEntry


class SarFile:
    def __init__(self, filename):
        self.entry = {}
        self.raf = open(filename, "rb")
        self.num = self._read_word()
        self.top = self._read_long()
        for _ in range(self.num):
            name = self._read_string()
            offset = self._read_long() + self.top
            length = self._read_long()
            self.entry[name] = SarEntry(name, offset, length)

    def _read_byte(self):
        b = self.raf.read(1)
        if not b:
            return -1
        return b[0]

    def _read_word(self):
        i = self._read_byte() << 8
        return i | self._read_byte()

    def _read_long(self):
        i = self._read_byte() << 24
        i |= self._read_byte() << 16
        i |= self._read_byte() << 8
        return i | self._read_byte()

    def _read_string(self):
        result = []
        while True:
            c = self._read_byte()
            if c == 0 or c == -1:
                break
            result.append(chr(c))
        return "".join(result)

    def size(self):
        return len(self.entry)

    def entries(self):
        return self.entry.values()

    def get_sar_entry(self, key):
        return self.entry.get(key)

    def get_input_stream(self, se):
        self.raf.seek(se.offset)
        return self.raf.read(se.length)

    def close(self):
        if self.raf:
            self.raf.close()
