"""E (Execute) commands - converted from ecmd/"""
import time
from commands.base import ECommand

class BtnCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "btn")

    def execute(self):
        self.debug("[ECommand] btn")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 7:
            ns.error("btn")
        else:
            from entry.nsbutton import NsButton
            ns.nd.btn.append(NsButton(
                ns.nd.eval_num(ns.get_arg(0)),
                ns.nd.eval_num(ns.get_arg(1)), ns.nd.eval_num(ns.get_arg(2)),
                ns.nd.eval_num(ns.get_arg(3)), ns.nd.eval_num(ns.get_arg(4)),
                ns.nd.eval_num(ns.get_arg(5)), ns.nd.eval_num(ns.get_arg(6))))
            ns.make_line_rest(7)

class BtndefCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "btndef")

    def execute(self):
        self.debug("[ECommand] btndef")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("btndef")
        else:
            ns.nd.btn_image = ns.nd.eval_str(ns.get_arg(0))
            ns.nd.btn_sel = -1
            ns.nd.btn.clear()
            ns.make_line_rest(1)

class Btnwait2Command(ECommand):
    def check(self, line):
        return self.check_command(line, "btnwait2")

    def execute(self):
        self.debug("[ECommand] btnwait2")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("btnwait2")

class BtnwaitCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "btnwait")

    def execute(self):
        self.debug("[ECommand] btnwait")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("btnwait")
        elif len(ns.nd.btn) == 0:
            ns.nd.click = False
            while True:
                time.sleep(0.1)
                if ns.nd.click:
                    break
                if not ns.storage_state == 0:
                    break
        else:
            ns.nd.btn_visible = True
            ns.nd.click = False
            k = -1
            while ns.storage_state == 0:
                if ns.nd.click:
                    ns.nd.click = False
                    k = -1
                    local_btn = None
                    for j in range(len(ns.nd.btn)):
                        local_btn = ns.nd.btn[j]
                        if (local_btn.x > ns.nd.click_x or
                            ns.nd.click_x >= local_btn.x + local_btn.width or
                            local_btn.y > ns.nd.click_y or
                            ns.nd.click_y >= local_btn.y + local_btn.height):
                            continue
                        k = j
                        break
                    if ns.nd.btn_sel != k:
                        ns.nd.btn_sel = k
                    else:
                        if ns.nd.btn_sel >= 0:
                            break
                    ns.tn.paint_b()
                time.sleep(0.1)
            if not ns.get_arg(0).startswith("%"):
                ns.error("btnwait")
            elif k >= 0:
                local_btn = ns.nd.btn[k]
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0)[1:])] = local_btn.no
            ns.nd.btn_visible = False
            ns.make_line_rest(1)

class ClickCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "click")

    def execute(self):
        self.debug("[ECommand] click")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("click")

class ClickposCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "clickpos")

    def execute(self):
        self.debug("[ECommand] clickpos")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("clickpos")
        # if ns.parse_args(True) < 2:
        #     ns.error("clickpos")
        # else:
        #     ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] = ns.nd.click_x
        #     ns.nd.value_num[ns.nd.eval_num(ns.get_arg(1))] = ns.nd.click_y
        #     ns.make_line_rest(2)

class DefineresetCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "definereset")

    def execute(self):
        self.debug("[ECommand] definereset")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("definereset")

class DelayCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "delay")

    def execute(self):
        self.debug("[ECommand] delay")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("delay")
        else:
            ns.tn.wait(ns.nd.eval_num(ns.get_arg(0)), True) #False)
            ns.make_line_rest(1)

class GettimerCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "gettimer")

    def execute(self):
        self.debug("[ECommand] gettimer")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("gettimer")
        # if ns.parse_args(True) < 1:
        #     ns.error("gettimer")
        # else:
        #     ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] = ns.tn.timer_read()
        #     ns.make_line_rest(1)

class InputstrCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "inputstr")

    def execute(self):
        self.debug("[ECommand] inputstr")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("inputstr")

class LookbackflushCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "lookbackflush")

    def execute(self):
        self.debug("[ECommand] lookbackflush")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("lookbackflush")

class ResetCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "reset")

    def execute(self):
        self.debug("[ECommand] reset")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        
        #FIXME:add null check
        if ns == None: 
            ns.debug("[ECommand] reset ns == null")
            return
        
        ns.error("reset")

class ResettimerCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "resettimer")

    def execute(self):
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.debug("[ECommand] resettimer")

        ns.set_ms_rest()
        ns.tn.timer_clear()

class RmodeCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "rmode")

    def execute(self):
        self.debug("[ECommand] rmode")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("rmode")

class SelectCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "select")

    def execute(self):
        self.debug("[ECommand] select")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()

        if ns.parse_args(True) % 2 != 0:
            ns.error("select")
        else:
            i = ns.get_arg_size()
            while True:
                for j in range(0, i, 2):
                    ns.nd.select.append(NsSelect(ns.get_arg(j),
                            ns.get_arg(j + 1), 
                            ns.nd.text.get_y(), 
                            ns.tn.put_mess(ns.nd.text, ns.get_arg(j), ns.nd.text_color, False, False), 
                            False))
                if not ns.arg_cont:
                    break
                try:
                    paramString = ns.read_line()
                    i = ns.parse_args(False)
                except Exception:  #IOException
                    pass
            if not ns.nd.fade_flag:
                ns.tn.paint_b()
            else:
                ns.tn.paint_f()
            ns.select_wait()

        # ns.nd.select_state = 2
        # ns.nd.select.clear()
        # ns.nd.selnum = -1
        # ns.nd.sel_skip_flag = False
        # ns.parse_args(True)
        # for i in range(ns.get_arg_size()):
        #     from entry.nsselect import NsSelect
        #     ns.nd.select.append(NsSelect(
        #         ns.nd.eval_str(ns.get_arg(i)), ns.get_arg(i),
        #         ns.nd.text.cur_y, 1, False, False))
        #     ns.tn.put_mess(ns.nd.text, ns.nd.eval_str(ns.get_arg(i)),
        #                    ns.nd.text_color, False, False)
        #     ns.nd.text.cur_y += 1
        # ns.select_wait()

class SelgosubCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "selgosub")

    def execute(self):
        self.debug("[ECommand] selgosub")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        
        if ns.parse_args(True) % 2 != 0:
            ns.error("selgosub")
        else:
            i = ns.get_arg_size()
            while True:
                for j in range(0, i, 2):
                    ns.nd.select.append(NsSelect(ns.get_arg(j),
                            ns.get_arg(j + 1), 
                            ns.nd.text.get_y(), 
                            ns.tn.put_mess(ns.nd.text, ns.get_arg(j), ns.nd.text_color, False, False), 
                            False))
                if not ns.arg_cont:
                    break
                try:
                    paramString = ns.read_line()
                    i = ns.parse_args(False)
                except Exception: #IOException
                    pass
            if not ns.nd.fade_flag:
                ns.tn.paint_b()
            else:
                ns.tn.paint_f()
            ns.select_wait()
        
        # ns.nd.select_state = 2
        # ns.nd.select.clear()
        # ns.nd.selnum = -1
        # ns.nd.sel_skip_flag = False
        # ns.parse_args(True)
        # i = 0
        # while i + 1 < ns.get_arg_size():
        #     from entry.nsselect import NsSelect
        #     ns.nd.select.append(NsSelect(
        #         ns.nd.eval_str(ns.get_arg(i)), ns.get_arg(i + 1),
        #         ns.nd.text.cur_y, 1, True, False))
        #     ns.tn.put_mess(ns.nd.text, ns.nd.eval_str(ns.get_arg(i)),
        #                    ns.nd.text_color, False, False)
        #     ns.nd.text.cur_y += 1
        #     i += 2
        # ns.select_wait()

class SelnumCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "selnum")

    def execute(self):
        self.debug("[ECommand] selnum")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        
        if ns.parse_args(True) < 2:
            ns.error("selnum")
        else:
            if not ns.get_arg(0).startswith("%"):
                ns.error("selnum")
                return
            
            ns.nd.selnum = ns.nd.eval_num(ns.get_arg(0)[1:])
            i = ns.get_arg_size()
            m = 0
            while True:
                for j in range(1 if m == 0 else 0, i, 1):
                    ns.nd.select.append(NsSelect(ns.get_arg(j),
                            ns.get_arg(j), 
                            str(m),
                            ns.nd.text.get_y(),
                            ns.tn.put_mess(ns.nd.text, ns.get_arg(j), ns.nd.text_color, False, False), 
                            False))
                    m += 1
                if not ns.arg_cont:
                    break
                try:
                    paramString = ns.read_line()
                    i = ns.parse_args(False)
                except Exception: #IOException
                    pass
            if not ns.nd.fade_flag:
                ns.tn.paint_b()
            else:
                ns.tn.paint_f()
            ns.select_wait()

        # ns.nd.select_state = 2
        # ns.nd.select.clear()
        # ns.nd.selnum = ns.nd.eval_num(ns.get_arg(0))
        # ns.nd.sel_skip_flag = False
        # ns.parse_args(True)
        # i = 1
        # while i + 1 < ns.get_arg_size():
        #     from entry.nsselect import NsSelect
        #     ns.nd.select.append(NsSelect(
        #         ns.nd.eval_str(ns.get_arg(i)), ns.get_arg(i + 1),
        #         ns.nd.text.cur_y, 1, False, False))
        #     ns.tn.put_mess(ns.nd.text, ns.nd.eval_str(ns.get_arg(i)),
        #                    ns.nd.text_color, False, False)
        #     ns.nd.text.cur_y += 1
        #     i += 2
        # ns.select_wait()

class SystemcallCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "systemcall")

    def execute(self):
        self.debug("[ECommand] systemcall")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("systemcall")

class TextspeedCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "textspeed")

    def execute(self):
        self.debug("[ECommand] textspeed")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("textspeed")

class TrapCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "trap")

    def execute(self):
        self.debug("[ECommand] trap")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("trap")

class WaitCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "wait")

    def execute(self):
        self.debug("[ECommand] wait")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("wait")

        # if ns.parse_args(True) < 1:
        #     ns.error("wait")
        # else:
        #     ns.tn.wait(ns.nd.eval_num(ns.get_arg(0)), True)
        #     ns.make_line_rest(1)

class WaittimerCommand(ECommand):
    def check(self, line):
        return self.check_command(line, "waittimer")

    def execute(self):
        self.debug("[ECommand] waittimer")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("waittimer")
        else:
            wait_ms = ns.nd.eval_num(ns.get_arg(0)) - ns.tn.timer_read()
            if wait_ms > 0:
                ns.tn.wait(wait_ms, False)
            ns.make_line_rest(1)
