"""NsValueStorage - Save/load game variables."""


class NsValueStorage:
    @staticmethod
    def save(stream, value_num, value_str, param1, param2):
        """Save numeric and string variables to stream."""
        try:
            for i in range(param1, param2 + 1):
                v = value_num[i]
                stream.write(bytes([v & 0xFF]))
                stream.write(bytes([(v >> 8) & 0xFF]))
                stream.write(bytes([(v >> 16) & 0xFF]))
                stream.write(bytes([(v >> 24) & 0xFF]))
                encoded = value_str[i].encode("shift_jis", errors="replace")
                if len(encoded) > 0:
                    stream.write(encoded)
                stream.write(bytes([0]))
        except Exception:
            print("IOException: save")

    @staticmethod
    def load(stream, value_num, value_str, param1, param2):
        """Load numeric and string variables from stream."""
        data = stream.read()
        NsValueStorage.load_from_bytes(data, value_num, value_str, param1, param2)

    @staticmethod
    def save_to_bytes(value_num, value_str, param1, param2):
        """Save variables to bytes."""
        result = bytearray()
        for i in range(param1, param2 + 1):
            v = value_num[i]
            # Convert signed int to unsigned 32-bit for storage
            if v < 0:
                v = v + 0x100000000
            result.append(v & 0xFF)
            result.append((v >> 8) & 0xFF)
            result.append((v >> 16) & 0xFF)
            result.append((v >> 24) & 0xFF)
            encoded = value_str[i].encode("shift_jis", errors="replace")
            result.extend(encoded)
            result.append(0)
        return bytes(result)

    @staticmethod
    def load_from_bytes(data, value_num, value_str, param1, param2):
        """Load variables from bytes."""
        pos = 0
        try:
            for i in range(param1, param2 + 1):
                if pos + 4 > len(data):
                    break
                raw = data[pos] | (data[pos + 1] << 8) | (data[pos + 2] << 16) | (data[pos + 3] << 24)
                # Convert unsigned 32-bit to signed int (like Java's int)
                value_num[i] = raw - 0x100000000 if raw >= 0x80000000 else raw
                pos += 4
                # Read null-terminated string
                end = pos
                while end < len(data) and data[end] != 0:
                    end += 1
                if end > pos:
                    value_str[i] = data[pos:end].decode("shift_jis", errors="replace")
                else:
                    value_str[i] = ""
                pos = end + 1
        except Exception:
            print("IOException: load")
