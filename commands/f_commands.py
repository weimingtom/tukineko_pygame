"""F (Full) commands - converted from fcmd/"""
from commands.base import FCommand


class GameCommand(FCommand):
    def check(self, line):
        return line.startswith("game")

    def execute(self):
        self.debug("[FCommand] game")

		#FIXME:add null check
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns is None:
            self.debug("[FCommand] game ns == null")
            return
        
        # ns.exit_flag = True
        ns.set_ms_rest()
        ns.tn.make_menu(ns.nd.savenumber, ns.path, ns.nd.savename_title)
        try:
            ns.goto_label("*start")
        except Exception:
            ns.error("game")

class IntlimitCommand(FCommand):
    def check(self, line):
        return self.check_command(line, "intlimit")

    def execute(self):
        self.debug("[FCommand] intlimit")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("intlimit")
        # if ns.parse_args(True) < 3:
        #     ns.error("intlimit")
        # else:
        #     var_no = ns.nd.eval_num(ns.get_arg(0))
        #     min_val = ns.nd.eval_num(ns.get_arg(1))
        #     max_val = ns.nd.eval_num(ns.get_arg(2))
        #     ns.nd.value_num[var_no] = max(min_val, min(ns.nd.value_num[var_no], max_val))
        #     ns.make_line_rest(3)

class SavenumberCommand(FCommand):
    def check(self, line):
        return self.check_command(line, "savenumber")

    def execute(self):
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.debug("[FCommand] savenumber")
        if ns.parse_args(True) < 1:
            ns.error("savenumber")
        else:
            ns.nd.savenumber = ns.nd.eval_num(ns.get_arg(0))
            # ns.tn.create_menu_save(ns.nd.savename_save)
            # ns.tn.create_menu_load(ns.nd.savename_load)
            if ns.nd.savenumber > 10:
                ns.nd.savenumber = 10
            ns.make_line_rest(1)






#class StrcolorCommand(FCommand):
#    def check(self, line):
#        return self.check_command(line, "strcolor")
#
#    def execute(self):
#        from parser.nscripter import NScripter
#        ns = NScripter.get_instance()
#        ns.debug("[FCommand] strcolor")


#class MenuCommand(FCommand):
#    def check(self, line):
#        return self.check_command(line, "menu")
#
#    def execute(self):
#        from parser.nscripter import NScripter
#        ns = NScripter.get_instance()
#        ns.debug("[FCommand] menu")
#        if ns.parse_args(True) < 1:
#            ns.error("menu")
#        else:
#            ns.tn.popup_menu_add(ns.get_arg(0))
#            ns.make_line_rest(1)


