"""VFE (Visual Full Execute) commands - converted from vfecmd/"""
from commands.base import VFECommand


class MesboxCommand(VFECommand):
    def check(self, line):
        return self.check_command(line, "mesbox")

    def execute(self):
        self.debug("[VFECommand] mesbox")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("mesbox");
