"""VE (Visual Execute) commands - converted from vecmd/"""
from commands.base import VECommand
import sys

class AutoclickCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "autoclick")

    def execute(self):
        self.debug("[VECommand] autoclick")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("autoclick")
        else:
            ns.nd.autoclick = ns.nd.eval_num(ns.get_arg(0))
            ns.make_line_rest(1)

class AviCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "avi")

    def execute(self):
        self.debug("[VECommand] avi")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("avi")

class BgCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "bg")

    def execute(self):
        self.debug("[VECommand] bg")
        
        from entry.nscolor import NsColor
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        
        #FIXME:add null check
        if ns is None:
            self.debug("[VECommand] bg ns == null")
            return
        
        if ns.parse_args(True) < 2:
            ns.error("bg")
        else:
            # ns.nd.bg_image = ns.nd.eval_str(ns.get_arg(0))
            # ns.nd.bg_effect = ns.nd.eval_num(ns.get_arg(1))
            # if ns.get_arg_size() > 2:
            #     ns.nd.bg_color = ns.nd.eval_color(ns.get_arg(2))
            # else:
            #     ns.nd.bg_color = None
            # ns.tn.paint_b()
            # if ns.nd.bg_effect != 0:
            #     ns.tn.wait(ns.nd.effect_blank, False)
            # ns.make_line_rest(2)

            if "black" == ns.get_arg(0):
                ns.nd.bg_color = NsColor.black
                ns.nd.bg_image = None
            elif "white" == ns.get_arg(0):
                ns.nd.bg_color = NsColor.white
                ns.nd.bg_image = None
            elif ns.get_arg(0).startswith("#"):
                ns.nd.bg_color = ns.nd.eval_color(ns.get_arg(0));
                ns.nd.bg_image = None
            else:
                ns.nd.bg_color = None
                ns.nd.bg_image = ns.nd.eval_str(ns.get_arg(0))
            ns.nd.bgEffect = ns.nd.eval_num(ns.get_arg(1))
            for i in range(0, 3, 1):
                ns.nd.shell[i] = None
            ns.tn.paint_b()
            ns.make_line_rest(2)

class BltCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "blt")

    def execute(self):
        self.debug("[VECommand] blt")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 8:
		    # FIXME:
            ns.error("bly")
        else:
            j = ns.nd.eval_num(ns.get_arg(0))
            k = ns.nd.eval_num(ns.get_arg(1))
            m = ns.nd.eval_num(ns.get_arg(2))
            n = ns.nd.eval_num(ns.get_arg(3))
            i1 = ns.nd.eval_num(ns.get_arg(4))
            i2 = ns.nd.eval_num(ns.get_arg(5))
            # FIXME:
            # int i3 =
            ns.nd.eval_num(ns.get_arg(6))
            # int i4 = 
            ns.nd.eval_num(ns.get_arg(7))
            ns.make_line_rest(8)
            # TODO:
            ns.tn.blt(j, k, m, n, i1, i2)
            ns.tn.paint_b()

class BrCommand(VECommand):
    def check(self, line):
        return line.startswith("br")

    def execute(self):
        self.debug("[VECommand] br")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.set_ms_rest()
        ns.tn.put_mess(ns.nd.text, "", ns.nd.text_color, True, False)
        if not ns.nd.fade_flag:
            ns.tn.paint_b()
        else:
            ns.tn.paint_f()

class ClCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "cl")

    def execute(self):
        self.debug("[VECommand] cl")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("cl")
        else:
            # pos = ns.nd.eval_str(ns.get_arg(0))
            # idx = {"l": 0, "c": 1, "r": 2}.get(pos, 1)
            # ns.nd.shell[idx] = None
            # ns.tn.paint_b()
            # ns.make_line_rest(1)
            if "l" == ns.nd.eval_str(ns.get_arg(0)):
                ns.nd.shell[0] = None
            elif "c" == ns.nd.eval_str(ns.get_arg(0)):
                ns.nd.shell[1] = None
            elif "r" == ns.nd.eval_str(ns.get_arg(0)):
                ns.nd.shell[2] = None
            else:
                ns.nd.shell[0] = None
                ns.nd.shell[1] = None
                ns.nd.shell[2] = None
            ns.tn.paint_b()
            ns.make_line_rest(2)

class CspCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "csp")

    def execute(self):
        self.debug("[VECommand] csp")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("csp")
        else:
            sp_no = ns.nd.eval_num(ns.get_arg(0))
            if sp_no >= -1:
                ns.nd.sprite[sp_no].visible = False
            else:
                for i in range(50):
                    ns.nd.sprite[i].visible = False
            ns.make_line_rest(1)

class DwaveCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "dwave")

    def execute(self):
        self.debug("[VECommand] dwave")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("dwave")

class DwaveloopCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "dwaveloop")

    def execute(self):
        self.debug("[VECommand] dwaveloop")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("dwaveloop")

class DwavestopCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "dwavestop")

    def execute(self):
        self.debug("[VECommand] dwavestop")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("dwavestop")

class ErasetextwindowCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "erasetextwindow")

    def execute(self):
        self.debug("[VECommand] erasetextwindow")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("erasetextwindow")

class LdCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "ld")

    def execute(self):
        self.debug("[VECommand] ld")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 3:
            ns.error("ld")
        else:
            # pos = ns.nd.eval_str(ns.get_arg(0))
            # image = ns.nd.eval_str(ns.get_arg(1))
            # effect_no = ns.nd.eval_num(ns.get_arg(2))
            # idx = {"l": 0, "c": 1, "r": 2}.get(pos, 1)
            # w = ns.tn.get_image_width(image)
            # h = ns.tn.get_image_height(image)
            # from entry.nsshell import NsShell
            # ns.nd.shell[idx] = NsShell(image, effect_no, w, h)
            # ns.tn.paint_b()
            # if effect_no != 0:
            #     ns.tn.wait(ns.nd.effect_blank, False)
            # ns.make_line_rest(3)
            j = 0
            if "l" == ns.nd.eval_str(ns.get_arg(0)):
                j = 0
            elif "r" == ns.nd.eval_str(ns.get_arg(0)):
                j = 2
            else:
                j = 1
            image_name = ns.nd.evalStr(ns.get_arg(1))
            ns.nd.shell[j] = NsShell(image_name,
                    ns.nd.eval_num(ns.get_arg(2)),
                    ns.tn.get_image_width(image_name),
                    ns.tn.get_image_height(image_name))
            ns.tn.paint_b()
            ns.make_line_rest(3)

class LocateCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "locate")

    def execute(self):
        self.debug("[VECommand] locate")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("locate")

class LspCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "lsp")

    def execute(self):
        self.debug("[VECommand] lsp")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        num = ns.parse_args(True)
        if num != 4 and num != 5:
            ns.error("lsp|lsph")
        else:
            sp_no = ns.nd.eval_num(ns.get_arg(0))
            ns.nd.sprite[sp_no].image = ns.nd.eval_str(ns.get_arg(1))
            ns.nd.sprite[sp_no].x = ns.nd.eval_num(ns.get_arg(2))
            ns.nd.sprite[sp_no].y = ns.nd.eval_num(ns.get_arg(3))
            if num == 5:
                ns.nd.sprite[sp_no].alpha = ns.nd.eval_num(ns.get_arg(4))
            ns.nd.sprite[sp_no].visible = True
            #ns.make_line_rest(4)

class LsphCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "lsph")

    def execute(self):
        self.debug("[VECommand] lsph")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        num = ns.parse_args(True)
        if num != 4 and num != 5:
            ns.error("lsp|lsph")
        else:
            sp_no = ns.nd.eval_num(ns.get_arg(0))
            ns.nd.sprite[sp_no].image = ns.nd.eval_str(ns.get_arg(1))
            ns.nd.sprite[sp_no].x = ns.nd.eval_num(ns.get_arg(2))
            ns.nd.sprite[sp_no].y = ns.nd.eval_num(ns.get_arg(3))
            if num == 5:
                ns.nd.sprite[sp_no].alpha = ns.nd.eval_num(ns.get_arg(4))
            ns.nd.sprite[sp_no].visible = False
            #ns.make_line_rest(4)

class MenuclickdefCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "menu_click_def")

    def execute(self):
        self.debug("[VECommand] menu_click_def")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("menu_click_def")

class MenuclickpageCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "menu_click_page")

    def execute(self):
        self.debug("[VECommand] menu_click_page")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("menu_click_page")

class MenuFullCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "menu_full")

    def execute(self):
        self.debug("[VECommand] menu_full")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("menu_full")

class MenuwindowCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "menu_window")

    def execute(self):
        self.debug("[VECommand] menu_window")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("menu_window")

class MonocroCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "monocro")

    def execute(self):
        self.debug("[VECommand] monocro")
        
        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        _ = sys.stderr.write("not implement: monocro\n")

class Mp3Command(VECommand):
    def check(self, line):
        return self.check_command(line, "mp3")

    def execute(self):
        self.debug("[VECommand] mp3")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("mp3")

class Mp3loopCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "mp3loop")

    def execute(self):
        self.debug("[VECommand] mp3loop")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("mp3loop")

class MspCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "msp")

    def execute(self):
        self.debug("[VECommand] msp")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 4:
            ns.error("msp")
        else:
            sp_no = ns.nd.eval_num(ns.get_arg(0))
            ns.nd.sprite[sp_no].x += ns.nd.eval_num(ns.get_arg(1))
            ns.nd.sprite[sp_no].y += ns.nd.eval_num(ns.get_arg(2))
            ns.nd.sprite[sp_no].alpha += ns.nd.eval_num(ns.get_arg(3))
            ns.make_line_rest(4)

class NegaCommand(VECommand):
    def check(self, line):
        return line.startswith("nega")

    def execute(self):
        self.debug("[VECommand] nega")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("nega")

class OfscpyCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "ofscpy")

    def execute(self):
        self.debug("[VECommand] ofscpy")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.set_ms_rest()
        _ = sys.stderr.write("not implement: ofscpy\n") #???cfscpy

class PlayCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "play")

    def execute(self):
        self.debug("[VECommand] play")
        
        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        # FIXME:
        _ = sys.stderr.write("not implement: play\n")
        #ns.error("play")

class PlayonceCommand(VECommand):
    def check(self, line):
        return line.startswith("playonce")

    def execute(self):
        self.debug("[VECommand] playonce")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("playonce")

class PlaystopCommand(VECommand):
    def check(self, line):
        return line.startswith("playstop")

    def execute(self):
        self.debug("[VECommand] playstop")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.set_ms_rest()
        # FIXME:
        _ = sys.stderr.write("not implement: playstop\n")
		#ns.error("playstop")

class PrintCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "print")

    def execute(self):
        self.debug("[VECommand] print")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("print")
        else:
            ns.tn.paint_b()
            ns.make_line_rest(1)

class PuttextCommand(VECommand):
    def check(self, line):
        return line.startswith("puttext")

    def execute(self):
        self.debug("[VECommand] puttext")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("puttext")
        # if ns.parse_args(True) < 1:
        #     ns.error("puttext")
        # else:
        #     ns.tn.put_mess(ns.nd.text, ns.nd.eval_str(ns.get_arg(0)),
        #                    ns.nd.text_color, True, False)
        #     ns.make_line_rest(1)

class QuakexCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "quakex")

    def execute(self):
        self.debug("[VECommand] quakex")
        
        import time
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("quakex")
        else:
            for i in range(0, ns.nd.eval_num(ns.get_arg(0)), 1):
                ns.nd.quakex += 1
                ns.tn.paint_b()
            try:
                time.sleep(ns.nd.eval_num(ns.get_arg(1)) / 1000.0)
            except Exception:
                pass
            ns.nd.quakex = 0
            ns.tn.paint_b()
            ns.make_line_rest(2)

class QuakeyCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "quakey")

    def execute(self):
        self.debug("[VECommand] quakey")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("quakey")
        else:
            for i in range(0, ns.nd.eval_num(ns.get_arg(0)), 1):
                ns.nd.quakey += 1
                ns.tn.paint_b()
            try:
                time.sleep(ns.nd.eval_num(ns.get_arg(1)) / 1000.0)
            except Exception:
                pass
            ns.nd.quakey = 0
            ns.tn.paint_b()
            ns.make_line_rest(2)

class StopCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "stop")

    def execute(self):
        self.debug("[VECommand] stop")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("stop")

class TalCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "tal")

    def execute(self):
        self.debug("[VECommand] tal")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("tal")
        
class TextclearCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "textclear")

    def execute(self):
        self.debug("[VECommand] textclear")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("textclear")

class TextoffCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "textoff")

    def execute(self):
        self.debug("[VECommand] textoff")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("textoff")

class TextonCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "texton")

    def execute(self):
        self.debug("[VECommand] texton")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("texton")

class VspCommand(VECommand):
    def check(self, line):
        return self.check_command(line, "vsp")

    def execute(self):
        self.debug("[VECommand] vsp")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("vsp")
        else:
            sp_no = ns.nd.eval_num(ns.get_arg(0))
            ns.nd.sprite[sp_no].visible = (ns.nd.eval_num(ns.get_arg(1)) == 1)
            ns.make_line_rest(2)

class WaveCommand(VECommand):
    def check(self, line):
        return line.startswith("wave")

    def execute(self):
        self.debug("[VECommand] wave")
        
        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        _ = sys.stderr.write("not implement: wave\n")

class WaveloopCommand(VECommand):
    def check(self, line):
        return line.startswith("waveloop")

    def execute(self):
        self.debug("[VECommand] waveloop")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("waveloop")

class WavestopCommand(VECommand):
    def check(self, line):
        return line.startswith("wavestop")

    def execute(self):
        self.debug("[VECommand] wavestop")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("wavestop")

# class BgCopyCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "bgcopy")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] bgcopy")

# class RspCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "rsp")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] rsp")
#         if ns.parse_args(True) < 1:
#             ns.error("rsp")
#         else:
#             sp_no = ns.nd.eval_num(ns.get_arg(0))
#             ns.nd.sprite[sp_no].visible = False
#             ns.nd.sprite[sp_no].image = None
#             ns.make_line_rest(1)

# class AmspCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "amsp")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] amsp")
#         if ns.parse_args(True) < 3:
#             ns.error("amsp")
#         else:
#             sp_no = ns.nd.eval_num(ns.get_arg(0))
#             ns.nd.sprite[sp_no].x = ns.nd.eval_num(ns.get_arg(1))
#             ns.nd.sprite[sp_no].y = ns.nd.eval_num(ns.get_arg(2))
#             if ns.get_arg_size() > 3:
#                 ns.nd.sprite[sp_no].alpha = ns.nd.eval_num(ns.get_arg(3))
#             ns.make_line_rest(3)

# class TextCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "text")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] text")
#         if ns.parse_args(True) < 1:
#             ns.error("text")
#         else:
#             if ns.nd.eval_num(ns.get_arg(0)) == 0:
#                 ns.nd.text_visible = False
#             else:
#                 ns.nd.text_visible = True
#             ns.tn.paint_b()
#             ns.make_line_rest(1)

# class ErasetextCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "erasetext")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] erasetext")
#         ns.nd.text_visible = False
#         ns.tn.paint_b()

# class OfscCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "ofsc")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] ofsc")

# class BarCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "bar")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] bar")

# class BarClearCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "barclear")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] barclear")

#class QuakeCommand(VECommand):
#    def check(self, line):
#        return self.check_command(line, "quake")
#
#    def execute(self):
#        from parser.nscripter import NScripter
#        ns = NScripter.get_instance()
#        ns.debug("[VECommand] quake")

# class BgcolorCommand(VECommand):
#     def check(self, line):
#         return self.check_command(line, "bgcolor")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[VECommand] bgcolor")
#         if ns.parse_args(True) < 1:
#             ns.error("bgcolor")
#         else:
#             ns.nd.bg_image = None
#             ns.nd.bg_color = ns.nd.eval_color(ns.get_arg(0))
#             ns.tn.paint_b()
#             ns.make_line_rest(1)

#class SpbtnCommand(ECommand):
#    def check(self, line):
#        return self.check_command(line, "spbtn")
#
#    def execute(self):
#        from parser.nscripter import NScripter
#        ns = NScripter.get_instance()
#        ns.debug("[ECommand] spbtn")
#        if ns.parse_args(True) < 2:
#            ns.error("spbtn")
#        else:
#            sp_no = ns.nd.eval_num(ns.get_arg(0))
#            sp_val = ns.nd.eval_num(ns.get_arg(1))
#            sp = ns.nd.sprite[sp_no]
#            from entry.nsbutton import NsButton
#            ns.nd.btn.append(NsButton(
#                sp_val, sp.x, sp.y,
#                ns.tn.get_image_width(sp.image),
#                ns.tn.get_image_height(sp.image), 0, 0))
#            ns.make_line_rest(2)
