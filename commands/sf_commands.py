"""SF (Setting Full) commands - converted from sfcmd/"""
from commands.base import SFCommand
import sys

class ArcCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "arc")

    def execute(self):
        self.debug("[SFCommand] arc")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.tn.init_sar(ns.path + "ARC.SAR")
        # if ns.parse_args(True) < 1:
        #     ns.error("arc")
        # else:
        #     ns.tn.init_sar(ns.nd.eval_str(ns.get_arg(0)))
        #     ns.make_line_rest(1)

class BgaliaCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "bgalia")

    def execute(self):
        self.debug("[SFCommand] bgalia")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("bgalia")
        # if ns.parse_args(True) < 2:
        #     ns.error("bgalia")
        # else:
        #     ns.nd.bg_alia_w = ns.nd.eval_num(ns.get_arg(0))
        #     ns.nd.bg_alia_h = ns.nd.eval_num(ns.get_arg(1))
        #     ns.make_line_rest(2)

class CdfadeoutCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "cdfadeout")

    def execute(self):
        self.debug("[SFCommand] cdfadeout")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("cdfadeout")
        else:
            ns.nd.cdfadeout = ns.nd.eval_num(ns.get_arg(0))
            ns.make_line_rest(1)

class ClickstrCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "clickstr")

    def execute(self):
        self.debug("[SFCommand] clickstr")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("clickstr")
        else:
            ns.nd.clickstr = ns.nd.eval_str(ns.get_arg(0))
            ns.nd.clickstr_line = ns.nd.eval_num(ns.get_arg(1))
            ns.make_line_rest(2)	

class ClickvoiceCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "clickvoice")

    def execute(self):
        self.debug("[SFCommand] clickvoice")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("clickvoice")

class DefaultfontCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "defaultfont")

    def execute(self):
        self.debug("[SFCommand] defaultfont")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("defaultfont")
        # if ns.parse_args(True) < 1:
        #     ns.error("defaultfont")
        # else:
        #     ns.nd.default_font = ns.nd.eval_str(ns.get_arg(0))
        #     ns.make_line_rest(1)

class DefSpeedCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "defspeed")

    def execute(self):
        self.debug("[SFCommand] defspeed")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("defspeed")
        else:
            # ns.nd.def_speed = ns.nd.eval_num(ns.get_arg(0))
            ns.nd.def_speed_low = ns.nd.eval_num(ns.get_arg(0));
            ns.nd.def_speed_middle = ns.nd.eval_num(ns.get_arg(1));
            ns.nd.def_speed_high = ns.nd.eval_num(ns.get_arg(2));        
            ns.make_line_rest(3)

class DsoundCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "dsound")

    def execute(self):
        self.debug("[SFCommand] dsound")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("dsound")

class EffectblankCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "effectblank")

    def execute(self):
        self.debug("[SFCommand] effectblank")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("effectblank")
        else:
            ns.nd.effect_blank = ns.nd.eval_num(ns.get_arg(0))
            ns.make_line_rest(1)

class EffectCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "effect")

    def execute(self):
        self.debug("[SFCommand] effect")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        kkk = ns.parse_args(True)
        from entry.nseffect import NsEffect
        if kkk == 2:
            ns.nd.effect[ns.nd.eval_num(ns.get_arg(0))] = NsEffect(
                ns.nd.eval_num(ns.get_arg(1))
            )
        elif kkk == 3:
            ns.nd.effect[ns.nd.eval_num(ns.get_arg(0))] = NsEffect(
                ns.nd.eval_num(ns.get_arg(1)),
                ns.nd.eval_num(ns.get_arg(2))
            )
        elif kkk == 4:
            ns.nd.effect[ns.nd.eval_num(ns.get_arg(0))] = NsEffect(
                ns.nd.eval_num(ns.get_arg(1)),
                ns.nd.eval_num(ns.get_arg(2)),
                ns.nd.eval_str(ns.get_arg(3))
            )
        else:
            ns.error("effect")

class FilelogCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "filelog")

    def execute(self):
        self.debug("[SFCommand] filelog")
        
        import os
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.set_ms_rest()
        ns.nd.filelog = True
        localFile = ns.path + "NSCRFLOG.DAT"
        if os.path.exists(localFile):
            NScripter._load_log_data(ns.path + "NSCRFLOG.DAT", ns.nd.fchk)

class GlobalonCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "globalon")

    def execute(self):
        self.debug("[SFCommand] globalon")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.set_ms_rest()
        ns.nd.globalon = True
        ns._load_global_data()

class HumanzCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "humanz")

    def execute(self):
        self.debug("[SFCommand] humanz")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("humanz")

class KillmenuCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "killmenu")

    def execute(self):
        self.debug("[SFCommand] killmenu")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("killmenu")

class LabellogCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "labellog")

    def execute(self):
        self.debug("[SFCommand] labellog")

        import os
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.set_ms_rest()
        ns.nd.labellog = True
        localFile = ns.path + "NSCRLLOG.DAT"
        if os.path.exists(localFile):
            NScripter.load_log_data(ns.path + "NSCRLLOG.DAT", ns.nd.lchk)

class LookbackbuttonCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "lookbackbutton")

    def execute(self):
        self.debug("[SFCommand] lookbackbutton")

        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        _ = sys.stderr.write("not implement: lookbackbutton\n")

class LookbackcolorCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "lookbackcolor")

    def execute(self):
        self.debug("[SFCommand] lookbackcolor")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("lookbackcolor")
        else:
            ns.nd.lookbackcolor = ns.nd.eval_color(ns.get_arg(0))
            ns.make_line_rest(1)

class LookbackvoiceCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "lookbackvoice")

    def execute(self):
        self.debug("[SFCommand] lookbackvoice")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("lookbackvoice")

class MenuselectcolorCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "menuselectcolor")

    def execute(self):
        self.debug("[SFCommand] menuselectcolor")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 3:
            ns.error("menuselectcolor")
        else:
            ns.nd.menuselectcolor_on = ns.nd.eval_color(ns.nd.eval_str(ns.get_arg(0)))
            ns.nd.menuselectcolor_out = ns.nd.eval_color(ns.nd.eval_str(ns.get_arg(1)))
            ns.nd.menuselectcolor_nosave = ns.nd.eval_color(ns.nd.eval_str(ns.get_arg(2)))
            ns.make_line_rest(3)

class MenuselectvoiceCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "menuselectvoice")

    def execute(self):
        self.debug("[SFCommand] menuselectvoice")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("menuselectvoice")

class MenusetwindowCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "menusetwindow")

    def execute(self):
        self.debug("[SFCommand] menusetwindow")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 7:
            ns.error("menusetwindow")
        else:
            ns.nd.menusetwindow_fx = ns.nd.eval_num(ns.get_arg(0))
            ns.nd.menusetwindow_fy = ns.nd.eval_num(ns.get_arg(1))
            ns.nd.menusetwindow_sx = ns.nd.eval_num(ns.get_arg(2))
            ns.nd.menusetwindow_sy = ns.nd.eval_num(ns.get_arg(3))
            ns.nd.menusetwindow_bold = ns.nd.eval_boolean(ns.get_arg(4))
            ns.nd.menusetwindow_shadow = ns.nd.eval_boolean(ns.get_arg(5))
            ns.nd.menusetwindow_color = ns.nd.eval_color(ns.get_arg(6))
            ns.make_line_rest(7)
        
class NsaCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "nsa")

    def execute(self):
        self.debug("[SFCommand] nsa")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        # if ns.parse_args(True) < 1:
        #     ns.error("nsa")
        # else:
        #     ns.tn.init_nsa(ns.nd.eval_str(ns.get_arg(0)))
        #     ns.make_line_rest(1)
        ns.tn.init_nsa(ns.path + "ARC.NSA")

class NumaliasCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "numalias")

    def execute(self):
        self.debug("[SFCommand] numalias")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("numalias")
        else:
            ns.nd.num_alias[ns.get_arg(0)] = ns.nd.eval_num(ns.get_arg(1))
            ns.make_line_rest(2)

class RlookbackCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "rlookback")

    def execute(self):
        self.debug("[SFCommand] rlookback")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("rlookback")

class RmenuCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "rmenu")

    def execute(self):
        self.debug("[SFCommand] rmenu")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        # if ns.parse_args(True) < 1:
        #     ns.error("rmenu")
        # else:
        #     ns.nd.rmenu = []
        #     for i in range(ns.get_arg_size()):
        #         ns.nd.rmenu.append(ns.get_arg(i))
        #     ns.make_line_rest(ns.get_arg_size())
        j = ns.parse_args(True)
        if j % 2 != 0:
            ns.error("rmenu")
        else:
            for i in range(0, j, 2):
                if "skip" == ns.nd.eval_str(ns.get_arg(i + 1)):
                    ns.nd.rmenu[0] = ns.nd.eval_str(ns.get_arg(i))
                    if ns.nd.rotate and len(ns.nd.rmenu[0]) >= 5:
                        ns.nd.rmenu[0] = ns.nd.rmenu[0][0:5]
                    ns.tn.popup_menu_add(ns.nd.rmenu[0])
                elif "reset" == ns.nd.eval_str(ns.get_arg(i + 1)):
                    ns.nd.rmenu[1] = ns.nd.eval_str(ns.get_arg(i))
                    if ns.nd.rotate and len(ns.nd.rmenu[1]) >= 5:
                        ns.nd.rmenu[1] = ns.nd.rmenu[1][0:5]
                    ns.tn.popup_menu_add(ns.nd.rmenu[1])
                elif "save" == ns.nd.eval_str(ns.get_arg(i + 1)):
                    ns.nd.rmenu[2] = ns.nd.eval_str(ns.get_arg(i))
                    if ns.nd.rotate and len(ns.nd.rmenu[2]) >= 5:
                        ns.nd.rmenu[2] = ns.nd.rmenu[2][0:5]
                    ns.tn.create_menu_save(ns.nd.rmenu[2])
                elif "load" == ns.nd.eval_str(ns.get_arg(i + 1)):
                    ns.nd.rmenu[3] = ns.nd.eval_str(ns.get_arg(i));
                    if ns.nd.rotate and len(ns.nd.rmenu[3]) >= 5:
                        ns.nd.rmenu[3] = ns.nd.rmenu[3][0:5]
                    ns.tn.create_menu_load(ns.nd.rmenu[3])
                elif "lookback" == ns.nd.eval_str(ns.get_arg(i + 1)):
                    ns.nd.rmenu[4] = ns.nd.eval_str(ns.get_arg(i))
                    if ns.nd.rotate and len(ns.nd.rmenu[4]) >= 5:
                        ns.nd.rmenu[4] = ns.nd.rmenu[4][0:5]
                    ns.tn.popup_menu_add(ns.nd.rmenu[4])
                elif "windowerase" == ns.nd.eval_str(ns.get_arg(i + 1)):
                    ns.nd.rmenu[5] = ns.nd.eval_str(ns.get_arg(i))
                    if ns.nd.rotate and len(ns.nd.rmenu[5]) >= 5:
                        ns.nd.rmenu[5] = ns.nd.rmenu[5][0:5]
                    ns.tn.popup_menu_add(ns.nd.rmenu[5])
                else:
                    ns.error("rmenu: " + ns.nd.eval_str(ns.get_arg(i)))

class RoffCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "roff")

    def execute(self):
        self.debug("[SFCommand] roff")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("roff")

class SavenameCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "savename")

    def execute(self):
        self.debug("[SFCommand] savename")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 3:
            ns.error("savename")
        else:
            ns.nd.savename_save = ns.nd.eval_str(ns.get_arg(0))
            ns.nd.savename_load = ns.nd.eval_str(ns.get_arg(1))
            ns.nd.savename_title = ns.nd.eval_str(ns.get_arg(2))
            ns.make_line_rest(3)

class SelectcolorCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "selectcolor")

    def execute(self):
        self.debug("[SFCommand] selectcolor")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("selectcolor")
        else:
            from entry.nscolor import NsColor
            ns.nd.select_color_on = ns.nd.eval_color(ns.get_arg(0))
            ns.nd.select_color_out = ns.nd.eval_color(ns.get_arg(1))
            ns.make_line_rest(2)

class SelectvoiceCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "selectvoice")

    def execute(self):
        self.debug("[SFCommand] selectvoice")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("selectvoice")
   
class SoundpressplginCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "soundpressplgin")

    def execute(self):
        self.debug("[SFCommand] soundpressplgin")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("soundpressplgin")

class SpiCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "spi")

    def execute(self):
        self.debug("[SFCommand] spi")

        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        sys.stderr.write("not implement: spi\n")

class StraliasCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "stralias")

    def execute(self):
        self.debug("[SFCommand] stralias")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("stralias")
        else:
            ns.nd.str_alias[ns.get_arg(0)] = ns.get_arg(1)
            ns.make_line_rest(2)

class TransmodeCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "transmode")

    def execute(self):
        self.debug("[SFCommand] transmode")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("transmode")

class UnderlineCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "underline")

    def execute(self):
        self.debug("[SFCommand] underline")

        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("underline")

class VersionstrCommand(SFCommand):
    def check(self, line):
        return self.check_command(line, "versionstr")

    def execute(self):
        self.debug("[SFCommand] versionstr")

        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        sys.stderr.write("not implement: versionstr\n") 