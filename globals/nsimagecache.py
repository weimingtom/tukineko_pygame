"""NsImageCache - Image cache with LRU-like behavior."""
import os
import io
import pygame
from .nsimage import NsImage


MAX_CACHE = 4


class NsImageCache:
    cache = []
    screen = None
    # Queue for deferred image loading (thread safety)
    _pending_loads = []
    _pending_lock = None

    @classmethod
    def init(cls, screen):
        cls.cache = []
        cls.screen = screen
        cls._pending_loads = []
        import threading
        cls._pending_lock = threading.Lock()

    @classmethod
    def set(cls, name):
        """Try to load image from file system directly. Returns True if found."""
        img = NsImage(name)
        if os.path.exists(name):
            try:
                loaded = pygame.image.load(name)
                img.image = loaded.convert_alpha()
            except Exception:
                img.image = None
        else:
            from .nsresource import NsResource
            img.image = NsResource.read_image(name)
        cls.cache.append(img)
        if len(cls.cache) > MAX_CACHE:
            cls.cache.pop(0)
        return img.image is not None

    @classmethod
    def get(cls, name):
        """Get image from cache or load from resource."""
        # Check cache first
        print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<NsImageCache.get", name)
        for cached in cls.cache:
            if cached.name == name:
                cls.cache.remove(cached)
                cls.cache.append(cached)
                return cached.get_image()

        # Not in cache, load it
        from .nsresource import NsResource
        img = NsImage(name)

        if os.path.exists(name):
            try:
                loaded = pygame.image.load(name)
                img.image = loaded.convert_alpha()
            except Exception:
                img.image = None
        else:
            img.image = NsResource.read_image(name)

        if img.image is not None:
            cls.cache.append(img)
            if len(cls.cache) > MAX_CACHE:
                cls.cache.pop(0)
        return img.get_image()

    @classmethod
    def process_pending(cls):
        """Process any pending image loads from sub-thread. Called from main thread."""
        if cls._pending_lock is None:
            return
        with cls._pending_lock:
            pending = cls._pending_loads[:]
            cls._pending_loads.clear()
        for img_name, raw_data in pending:
            try:
                if raw_data is not None:
                    loaded = pygame.image.load(io.BytesIO(raw_data))
                    loaded = loaded.convert_alpha()
                else:
                    filepath = img_name
                    if os.path.exists(filepath):
                        loaded = pygame.image.load(filepath)
                        loaded = loaded.convert_alpha()
                    else:
                        continue
                # Update cache
                for cached in cls.cache:
                    if cached.name == img_name:
                        cached.image = loaded
                        break
            except Exception:
                pass
