"""NsaFile - NSA archive reader."""


from .nsa_entry import NsaEntry


class NsaFile:
    def __init__(self, filename):
        self.entry = {}
        self.raf = open(filename, "rb")
        self.num = self._read_word()
        self.top = self._read_long()
        for _ in range(self.num):
            name = self._read_string()
            k = self._read_byte()
            offset = self._read_long() + self.top
            j = self._read_long()
            m = self._read_long()
            self.entry[name] = NsaEntry(name, offset, j, k, m)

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

    def get_nsa_entry(self, key):
        return self.entry.get(key)

    def get_input_stream(self, ne):
        if ne.type != 0:
            raise IOError("Not support non-raw type nsa entry.")
        self.raf.seek(ne.offset)
        return self.raf.read(ne.length)

    def close(self):
        if self.raf:
            self.raf.close()
