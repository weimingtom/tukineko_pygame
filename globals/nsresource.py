"""NsResource - Resource loading from archives or file system."""
import os
import io
import pygame


class NsResource:
    sar = None
    nsa = None
    log = {}

    @classmethod
    def init_log(cls, logtable):
        cls.log = logtable

    @classmethod
    def init_sar(cls, filename, tn=None):
        try:
            from file.sar_file import SarFile
            cls.sar = SarFile(filename)
            cls.nsa = None
        except Exception:
            print(f"resource: {filename}")

    @classmethod
    def init_nsa(cls, filename, tn=None):
        try:
            from file.nsa_file import NsaFile
            cls.sar = None
            cls.nsa = NsaFile(filename)
        except Exception:
            print(f"resource: {filename}")

    @classmethod
    def read(cls, key):
        """Read raw bytes from archive or file system."""
        bytes_data = None
        try:
            if cls.sar is not None:
                entry = cls.sar.get_sar_entry(key)
                if entry is None:
                    print(f"no resource: {key}")
                    return None
                bytes_data = cls.sar.get_input_stream(entry)
            elif cls.nsa is not None:
                entry = cls.nsa.get_nsa_entry(key)
                if entry is None:
                    print(f"no resource: {key}")
                    return None
                bytes_data = cls.nsa.get_input_stream(entry)
            elif os.path.exists(key):
                with open(key, "rb") as f:
                    bytes_data = f.read()
        except Exception:
            print("read resource")

        key_upper = key.upper()
        if key_upper not in cls.log:
            cls.log[key_upper] = 1
        return bytes_data

    @classmethod
    def read_image(cls, key):
        """Read image from archive or file system."""
        j = 0
        i = 0
        if key.startswith(":"):
            if key.startswith(":a;"):
                i = 1
                j = 3
            elif key.startswith(":c;"):
                j = 3
            else:
                print(f"image: {key}")
                return None

        bytes_data = cls.read(key[j:])
        if bytes_data is None:
            if os.path.exists(key[j:]):
                try:
                    image = pygame.image.load(key[j:])
                    try:
                        image = image.convert_alpha()
                    except Exception:
                        # Fallback: convert without alpha
                        image = image.convert()
                    if i == 1:
                        return cls.make_alpha(image)
                    return image
                except Exception:
                    return None
            return None

        try:
            image = pygame.image.load(io.BytesIO(bytes_data))
            try:
                image = image.convert_alpha()
            except Exception:
                image = image.convert()
        except Exception:
            print("read resource image")
            return None

        if i == 1:
            return cls.make_alpha(image)
        return image

    @classmethod
    def make_alpha(cls, image):
        """Create alpha channel from right half of image."""
        w = image.get_width()
        h = image.get_height()
        result = pygame.Surface((w // 2, h), pygame.SRCALPHA)
        try:
            arr = pygame.surfarray.pixels3d(image)
            for y in range(h):
                for x in range(w // 2):
                    alpha = 255 if arr[x + w // 2, y, 0] < 64 else 0
                    result.set_at((x, y), (int(arr[x, y, 0]), int(arr[x, y, 1]), int(arr[x, y, 2]), alpha))
        except Exception:
            # Fallback to get_at/set_at
            for y in range(h):
                for x in range(w // 2):
                    alpha_pixel = image.get_at((x + w // 2, y))
                    alpha = 255 if alpha_pixel[0] < 64 else 0
                    color = image.get_at((x, y))
                    result.set_at((x, y), (color[0], color[1], color[2], alpha))
        return result
