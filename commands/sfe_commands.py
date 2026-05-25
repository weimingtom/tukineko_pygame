"""SFE (Setting Full Execute) commands - converted from sfecmd/"""
from commands.base import SFECommand
import sys

class CaptionCommand(SFECommand):
    def check(self, line):
        return self.check_command(line, "caption")

    def execute(self):
        self.debug("[SFECommand] caption")
        _ = sys.stderr.write("not implement: caption\n")
        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        # if ns.parse_args(True) < 1:
        #     ns.error("caption")
        # else:
        #     ns.nd.caption = ns.nd.eval_str(ns.get_arg(0))
        #     ns.make_line_rest(1)

class GetversionCommand(SFECommand):
    def check(self, line):
        return self.check_command(line, "getversion")

    def execute(self):
        self.debug("[SFECommand] getversion")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("getversion")
        else:
            if not ns.get_arg(0).startswith("%"):
                ns.error("getversion")
            else:
                ns.nd.valueNum[ns.nd.eval_num(ns.get_arg(0)[1:])] = 999
            ns.make_line_rest(1)

class MousecursorCommand(SFECommand):
    def check(self, line):
        return self.check_command(line, "mousecursor")

    def execute(self):                    
        self.debug("[SFECommand] mousecursor")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("mousecursor")

class WindoweffectCommand(SFECommand):
    def check(self, line):
        return self.check_command(line, "windoweffect")

    def execute(self):
        self.debug("[SFECommand] windoweffect")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        kkk: int = ns.parse_args(True)
        from entry.nseffect import NsEffect
        #FIXME: put/Add -> set
        if kkk == 1:
            ns.nd.effect["window"] = NsEffect(
                ns.nd.eval_num(ns.get_arg(0))
            )
        elif kkk == 2:
            ns.nd.effect["window"] = NsEffect(
                ns.nd.eval_num(ns.get_arg(0)),
                ns.nd.eval_num(ns.get_arg(1))
            )
        elif kkk == 3:
            ns.nd.effect["window"] = NsEffect(
                ns.nd.eval_num(ns.get_arg(0)),
                ns.nd.eval_num(ns.get_arg(1)),
                ns.nd.eval_str(ns.get_arg(2))
            )
        else:
            ns.error("windoweffect")






