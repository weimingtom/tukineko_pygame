"""NsTimer - Timer for game timing."""


import threading
import time


class NsTimer:
    def __init__(self, timer=0):
        self.timer = timer
        self._clear = False
        self._loop = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def _run(self):
        while self._loop:
            if self._clear:
                self._clear = False
                self.timer = -1
            self.timer += 1
            time.sleep(0.001)

    def clear(self):
        self._clear = True

    def read(self):
        return self.timer

    def exit(self):
        self._loop = False
