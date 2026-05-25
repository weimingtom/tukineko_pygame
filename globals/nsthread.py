"""NsThread - Thread wrapper for running NScripter."""


import threading


class NsThread:
    def __init__(self, ns, name="NsThread"):
        self.ns = ns
        self._thread = threading.Thread(target=self._run, name=name, daemon=True)

    def _run(self):
        self.ns.run()

    def start(self):
        self._thread.start()
