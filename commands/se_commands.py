"""SE (Setting Execute) commands - converted from secmd/"""
from commands.base import SECommand
import sys

from entry.nstext import NsText


class AbssetcursorCommand(SECommand):
    def check(self, line):
        return self.check_command(line, "abssetcursor")

    def execute(self):
        self.debug("[SECommand] abssetcursor")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("abssetcursor")

class SetcursorCommand(SECommand):
    def check(self, line):
        return self.check_command(line, "setcursor")

    def execute(self):
        self.debug("[SECommand] setcursor")
        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        _ = sys.stderr.write("not implement: setcursor\n")

class SetwindowCommand(SECommand):
    def check(self, line):
        return self.check_command(line, "setwindow")

    def execute(self):
        self.debug("[SECommand] setwindow")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()

        #FIXME:add null check
        if ns is None: 
            self.debug("[SECommand] setwindow ns == null");
            return
        
        if ns.parse_args(True) < 14:
            ns.error("setwindow")
        else:
            ns.nd.twin_lx = ns.nd.eval_num(ns.get_arg(0))
            ns.nd.twin_ly = ns.nd.eval_num(ns.get_arg(1))
            ns.nd.twin_lw = ns.nd.eval_num(ns.get_arg(2))
            ns.nd.twin_lh = ns.nd.eval_num(ns.get_arg(3))
            ns.nd.twin_fw = ns.nd.eval_num(ns.get_arg(4))
            ns.nd.twin_fh = ns.nd.eval_num(ns.get_arg(5))
            ns.nd.twin_sw = ns.nd.eval_num(ns.get_arg(6))
            ns.nd.twin_sh = ns.nd.eval_num(ns.get_arg(7))
            ns.nd.twin_speed = ns.nd.eval_num(ns.get_arg(8))

            ns.nd.twin_bold = False
            ns.nd.twin_shadow = ns.nd.eval_boolean(ns.get_arg(10))

            i = 0
            if ns.get_arg(11).startswith("#"):
                ns.nd.twinColor = ns.nd.eval_color(ns.get_arg(11))
                ns.nd.twinImage = None
                ns.nd.twin_hx = ns.nd.eval_num(ns.get_arg(12))
                ns.nd.twin_hy = ns.nd.eval_num(ns.get_arg(13))
                ns.nd.twin_ex = ns.nd.eval_num(ns.get_arg(14))
                ns.nd.twin_ey = ns.nd.eval_num(ns.get_arg(15))
                i = 16
            else:
                ns.nd.twin_color = None
                ns.nd.twin_image = ns.nd.eval_str(ns.get_arg(11))
                ns.nd.twin_hx = ns.nd.eval_num(ns.get_arg(12))
                ns.nd.twin_hy = ns.nd.eval_num(ns.get_arg(13))
                i = 14

            #ns.nd.text.set_size(ns.nd.twin_lw, ns.nd.twin_lh)
            ns.nd.text = NsText(ns.nd.twin_lw, ns.nd.twin_lh)
            ns.make_line_rest(i)
