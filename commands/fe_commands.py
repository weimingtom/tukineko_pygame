"""FE (Full Execute) commands - converted from fecmd/"""
from nt import error
from commands.base import FECommand
import sys

class AddCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "add")

    def execute(self):
        self.debug("[FECommand] add")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("add")
        else:
            if not ns.get_arg(0).startswith("%"):
                ns.error("add")
            else:
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0)[1:])] += ns.nd.eval_num(ns.get_arg(1))
            ns.make_line_rest(2)

class AtoiCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "atoi")

    def execute(self):
        self.debug("[FECommand] atoi")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("atoi")
        # if ns.parse_args(True) < 2:
        #     ns.error("atoi")
        # else:
        #     try:
        #         ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] = int(ns.nd.eval_str(ns.get_arg(1)))
        #     except ValueError:
        #         ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] = 0
        #     ns.make_line_rest(2)

class CmpCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "cmp")

    def execute(self):
        self.debug("[FECommand] cmp")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 3:
            ns.error("cmp")
        elif not ns.get_arg(0).startswith("%"):
            ns.error("cmp")
        else:
            ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0)[1:])] = ns.nd.eval_str(
                self.string_compareto(ns.get_arg(1), ns.get_arg(2)))
            ns.make_line_rest(3)

    def string_compareto(self, str1, str2):
        min_len = min(len(str1), len(str2))
        for i in range(min_len):
            if str1[i] != str2[i]:
                return ord(str1[i]) - ord(str2[i])
        return len(str1) - len(str2)

class DateCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "date")

    def execute(self):
        self.debug("[FECommand] date")
        
        import datetime
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 3:
            ns.error("date")
        else:
            now = datetime.datetime.now()
            if (ns.get_arg(0).startswith("%") and 
                ns.get_arg(1).startswith("%") and 
                ns.get_arg(2).startswith("%")):
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] = now.year
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(1))] = now.month
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(2))] = now.day
            else:
                ns.error("date")
            ns.make_line_rest(3)

class DecCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "dec")

    def execute(self):
        self.debug("[FECommand] dec")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("dec")
        else:
            if not ns.get_arg(0).startswith("%"):
                ns.error("dec")
            else:
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0)[1:])] -= 1
            ns.make_line_rest(1)

class DivCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "div")

    def execute(self):
        self.debug("[FECommand] div")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("div")

        # if ns.parse_args(True) < 2:
        #     ns.error("div")
        # else:
        #     divisor = ns.nd.eval_num(ns.get_arg(1))
        #     if divisor != 0:
        #         ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] //= divisor
        #     ns.make_line_rest(2)

class EndCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "end")

    def execute(self):
        self.debug("[FECommand] end")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.set_ms_rest()
        ns.exit_flag = True
        # ns.storage_state = 3

class GetiniCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "getini")

    def execute(self):
        self.debug("[FECommand] getini")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("getini")

class GetregCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "getreg")

    def execute(self):
        self.debug("[FECommand] getreg")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("getreg")

class GosubCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "gosub")

    def execute(self):
        self.debug("[FECommand] gosub")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("gosub")
        elif ns.nd.gosub_pos >= 8:
            ns.error("gosub: nesting")
        else:
            try:
                ns.nd.gosub[ns.nd.gosub_pos].retpos = ns.get_file_pointer()
                ns.nd.gosub[ns.nd.gosub_pos].rest = ns.line_rest
                ns.nd.gosub_pos += 1
                ns.goto_label(ns.nd.eval_str(ns.get_arg(0)))
            except Exception:
                ns.error("gosub")
            ns.make_line_rest(1)

class GotoCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "goto")

    def execute(self):
        self.debug("[FECommand] goto")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("goto")
        else:
            try:
                ns.goto_label(ns.nd.eval_str(ns.get_arg(0)))
            except Exception:
                ns.error("goto")
            ns.make_line_rest(1)

class IfCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "if")

    def execute(self):
        self.debug("[FECommand] if")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        # ns.parse_args(True)
        # if ns.get_arg_size() >= 3 and ns.get_arg(1) == "goto":
        #     if ns.nd.eval_num(ns.get_arg(0)) != 0:
        #         ns.goto_label(ns.nd.eval_str(ns.get_arg(2)))
        # elif ns.get_arg_size() >= 3 and ns.get_arg(1) == "gosub":
        #     if ns.nd.eval_num(ns.get_arg(0)) != 0:
        #         ns.nd.gosub[ns.nd.gosub_pos].retpos = ns.get_file_pointer()
        #         ns.nd.gosub[ns.nd.gosub_pos].rest = ns.line_rest
        #         ns.nd.gosub_pos += 1
        #         ns.goto_label(ns.nd.eval_str(ns.get_arg(2)))
        # else:
        #     ns.make_line_rest(1)

        bl = True # ???
        j = 1
        k = 0
        i1 = 0
        m = 0
        _ = ns.parse_args(True)
        while True:
            str_ = ns.get_arg(k)
            if "fchk" == str_:
                k += 1
                bl = ns.nd.eval_str(ns.get_arg(k)).upper() in ns.nd.fchk
            elif "lchk" == str_:
                k += 1
                bl = ns.get_arg(k)[1:].upper() in ns.nd.lchk
            else:
                n = 0
                while True:
                    n = str_.find(">=")
                    if n >= 0:
                        i1 = n + 2
                        m = 0
                        break
                    n = str_.find("<=")
                    if n >= 0:
                        i1 = n + 2
                        m = 1
                        break
                    n = str_.find("<>")
                    if n >= 0:
                        i1 = n + 2
                        m = 2
                        break
                    n = str_.find("!=")
                    if n >= 0:
                        i1 = n + 2
                        m = 2
                        break
                    n = str_.find("==")
                    if n >= 0:
                        i1 = n + 2
                        m = 3
                        break
                    n = str_.find("=")
                    if n >= 0:
                        i1 = n + 1
                        m = 3
                        break
                    n = str_.find(">")
                    if n >= 0:
                        i1 = n + 1
                        m = 4
                        break
                    n = str_.find("<")
                    if n >= 0:
                        i1 = n + 1
                        m = 5
                        break
                    break
                if n < 0:
                    ns.error( "if: " + str(n))
                    return
                i2 = ns.nd.eval_num(str_[0:n])
                i3 = ns.nd.eval_num(str_[i1:])
                if m == 0:
                    bl = i2 >= i3
                elif m == 1:
                    bl = i2 <= i3
                elif m == 2:
                    bl = i2 != i3
                elif m == 3:
                    bl = i2 == i3
                elif m == 4:
                    bl = i2 > i3
                elif m == 5:
                    bl = i2 < i3
            if not bl: #if
                j = 0
            if "&" != ns.get_arg(k + 1) and "&&" != ns.get_arg(k + 1):
                break
            k += 2
        if j == 1:
            ns.make_line_rest(k + 1)
        else:
            ns.line_rest = None

class IncCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "inc")

    def execute(self):
        self.debug("[FECommand] inc")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("inc")
        else:
            if not ns.get_arg(0).startswith("%"):
                ns.error("inc")
            else:
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0)[1:])] += 1
            ns.make_line_rest(1)

class ItoaCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "itoa")

    def execute(self):
        self.debug("[FECommand] itoa")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("itoa")
        # if ns.parse_args(True) < 2:
        #     ns.error("itoa")
        # else:
        #     ns.nd.value_str[ns.nd.eval_num(ns.get_arg(0)[1:])] = str(ns.nd.eval_num(ns.get_arg(1)))
        #     ns.make_line_rest(2)

class JumpbCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "jumpb")

    def execute(self):
        self.debug("[FECommand] jumpb")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        try:
            ns.set_file_pointer(ns.nd.jump_back)
        except Exception:
            pass
        ns.nd.history_pos = 0
        ns.nd.history_count = 0
        ns.line_rest = None

class JumpfCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "jumpf")

    def execute(self):
        self.debug("[FECommand] jumpf")
       
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.line_rest = None
        while True:
            try:
                paramString = ns.read_line()
                if paramString.startswith("~"):
                    break
                continue
            except Exception: #IOException) {
                pass
            ns.error("jumpf")
        try:
            ns.nd.jumpBack = ns.getFilePointer();
        except Exception:
            pass

class LoadgameCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "loadgame")

    def execute(self):
        self.debug("[FECommand] loadgame")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("loadgame")
        else:
            ns.storage_state = 2
            ns.load_loca_data("SAVE" + str(ns.nd.eval_num(ns.get_arg(0))) + ".DAT")
            ns.make_line_rest(1)

class ModCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "mod")

    def execute(self):
        self.debug("[FECommand] mod")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("mod")

        # if ns.parse_args(True) < 2:
        #     ns.error("mod")
        # else:
        #     divisor = ns.nd.eval_num(ns.get_arg(1))
        #     if divisor != 0:
        #         ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] %= divisor
        #     ns.make_line_rest(2)

class MovCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "mov")

    def execute(self):
        self.debug("[FECommand] mov")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("mov")
        else:
            arg0 = ns.get_arg(0)
            arg1 = ns.get_arg(1)
            if arg0.startswith("%"):
                ns.nd.value_num[ns.nd.eval_num(arg0[1:])] = ns.nd.eval_num(arg1)
            elif arg0.startswith("$"):
                ns.nd.value_str[ns.nd.eval_num(arg0[1:])] = ns.nd.eval_str(arg1)
            ns.make_line_rest(2)

class MulCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "mul")

    def execute(self):
        self.debug("[FECommand] mul")
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("mul")

        # if ns.parse_args(True) < 2:
        #     ns.error("mul")
        # else:
        #     ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] *= ns.nd.eval_num(ns.get_arg(1))
        #     ns.make_line_rest(2)

class NotifCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "notif")

    def execute(self):
        self.debug("[FECommand] notif")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        # ns.parse_args(True)
        # if ns.get_arg_size() >= 3 and ns.get_arg(1) == "goto":
        #     if ns.nd.eval_num(ns.get_arg(0)) == 0:
        #         ns.goto_label(ns.nd.eval_str(ns.get_arg(2)))
        # elif ns.get_arg_size() >= 3 and ns.get_arg(1) == "gosub":
        #     if ns.nd.eval_num(ns.get_arg(0)) == 0:
        #         ns.nd.gosub[ns.nd.gosub_pos].retpos = ns.get_file_pointer()
        #         ns.nd.gosub[ns.nd.gosub_pos].rest = ns.line_rest
        #         ns.nd.gosub_pos += 1
        #         ns.goto_label(ns.nd.eval_str(ns.get_arg(2)))
        # else:
        #     ns.make_line_rest(1)

        bl = True # ???
        j = 1
        k = 0
        i1 = 0
        m = 0
        _ = ns.parse_args(True)
        while True:
            str_ = ns.get_arg(k)
            if "fchk" == str_:
                k += 1
                bl = ns.nd.eval_str(ns.get_arg(k)).upper() in ns.nd.fchk
            elif "lchk" == str_:
                k += 1
                bl = ns.get_arg(k)[1:].upper() in ns.nd.lchk
            else:
                n = 0
                while True:
                    n = str_.find(">=")
                    if n >= 0:
                        i1 = n + 2
                        m = 0
                        break
                    n = str_.find("<=")
                    if n >= 0:
                        i1 = n + 2
                        m = 1
                        break
                    n = str_.find("<>")
                    if n >= 0:
                        i1 = n + 2
                        m = 2
                        break
                    n = str_.find("!=")
                    if n >= 0:
                        i1 = n + 2
                        m = 2
                        break
                    n = str_.find("==")
                    if n >= 0:
                        i1 = n + 2
                        m = 3
                        break
                    n = str_.find("=")
                    if n >= 0:
                        i1 = n + 1
                        m = 3
                        break
                    n = str_.find(">")
                    if n >= 0:
                        i1 = n + 1
                        m = 4
                        break
                    n = str_.find("<")
                    if n >= 0:
                        i1 = n + 1
                        m = 5
                        break
                    break
                if n < 0:
                    ns.error( "if: " + str(n))
                    return
                i2 = ns.nd.eval_num(str_[0:n])
                i3 = ns.nd.eval_num(str_[i1:])
                if m == 0:
                    bl = i2 >= i3
                elif m == 1:
                    bl = i2 <= i3
                elif m == 2:
                    bl = i2 != i3
                elif m == 3:
                    bl = i2 == i3
                elif m == 4:
                    bl = i2 > i3
                elif m == 5:
                    bl = i2 < i3
            if bl: #notif
                j = 0
            if "&" != ns.get_arg(k + 1) and "&&" != ns.get_arg(k + 1):
                break
            k += 2
        if j == 1:
            ns.make_line_rest(k + 1)
        else:
            ns.line_rest = None

class ReturnCommand(FECommand):
    def check(self, line):
        return line.startswith("return") #self.check_command(line, "return")

    def execute(self):
        self.debug("[FECommand] return")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        # ns.nd.gosub_pos -= 1
        # ns.set_file_pointer(ns.nd.gosub[ns.nd.gosub_pos].retpos)
        # ns.line_rest = ns.nd.gosub[ns.nd.gosub_pos].rest
        ns.set_ms_rest()
        ns.nd.history_pos = 0
        ns.nd.history_count = 0
        ns.nd.gosub_pos -= 1
        try:
            ns.set_file_pointer(ns.nd.gosub[ns.nd.gosub_pos].retpos)
        except Exception: # (IOException) {
            import traceback
            traceback.print_exc()
            ns.error("return")
        ns.line_rest = ns.nd.gosub[ns.nd.gosub_pos].rest

class Rnd2Command(FECommand):
    def check(self, line):
        return self.check_command(line, "rnd2")

    def execute(self):
        self.debug("[FECommand] rnd2")
        
        # import random
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        ns.error("rnd2")
        
        # if ns.parse_args(True) < 3:
        #     ns.error("rnd2")
        # else:
        #     min_val = ns.nd.eval_num(ns.get_arg(1))
        #     max_val = ns.nd.eval_num(ns.get_arg(2))
        #     ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] = random.randint(min_val, max_val)
        #     ns.make_line_rest(3)

class RndCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "rnd")

    def execute(self):
        self.debug("[FECommand] rnd")
        
        import time
        import random
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("rnd")
        else:
            if ns.get_arg(0).startswith("%"):
                random.seed(time.time())
                random_val = random.randint(0, 100) / 100.0
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0)[1:])] = int(random_val * ns.nd.eval_num(ns.get_arg(1)))
            else:
                ns.error("rnd")
            ns.make_line_rest(2)

class SavegameCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "savegame")

    def execute(self):
        self.debug("[FECommand] savegame")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("savegame")
        else:
            ns.storage_state = 1
            ns.save_local_data("SAVE" + str(ns.nd.eval_num(ns.get_arg(0))) + ".DAT")
            ns.make_line_rest(1)

class SaveoffCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "saveoff")

    def execute(self):
        self.debug("[FECommand] saveoff")

        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        sys.stderr.write("not implement: saveoff\n")

class SaveonCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "saveon")

    def execute(self):
        self.debug("[FECommand] saveon")
        
        # from parser.nscripter import NScripter
        # ns = NScripter.get_instance()
        sys.stderr.write("not implement: saveon\n")

class SkipCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "skip")

    def execute(self):
        self.debug("[FECommand] skip")
        
        j = 0
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 1:
            ns.error("skip")
        else:
            #ns.nd.skip = ns.nd.eval_num(ns.get_arg(0))
            i = ns.nd.eval_num(ns.get_arg(0))
            if i < 0:
                if i < -99 or ns.nd.history_count < -i:
                    ns.error("skip:" + str(i))
                else:
                    try:
                        ns.backHistory(-i)
                    except Exception: # (IOException) {
                        ns.error("skip-")
            elif i > 1:
                for j in range(0, i - 1, 1):
                    try:
                        ns.read_line()
                    except Exception: #} catch (IOException) {
                        ns.error("skip+")
            ns.make_line_rest(1)

class SubCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "sub")

    def execute(self):
        self.debug("[FECommand] sub")
        
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 2:
            ns.error("sub")
        elif not ns.get_arg(0).startswith("%"):
            ns.error("sub")
        else:
            ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0)[1:])] -= ns.nd.eval_num(ns.get_arg(1))
            #ns.make_line_rest(2)

class TimeCommand(FECommand):
    def check(self, line):
        return self.check_command(line, "time")

    def execute(self):
        self.debug("[FECommand] time")
        
        import datetime
        from parser.nscripter import NScripter
        ns = NScripter.get_instance()
        if ns.parse_args(True) < 3:
            ns.error("time")
        else:
            now = datetime.datetime.now()
            if (ns.get_arg(0).startswith("%") and
                ns.get_arg(1).startswith("%") and
                ns.get_arg(2).startswith("%")):
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] = now.hour
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(1))] = now.minute
                ns.nd.value_num[ns.nd.eval_num(ns.get_arg(2))] = now.second
            else:
                ns.error("time")
            ns.make_line_rest(3)

# class Mov3Command(FECommand):
#     def check(self, line):
#         return self.check_command(line, "mov3")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] mov3")
#         if ns.parse_args(True) < 6:
#             ns.error("mov3")
#         else:
#             for i in range(0, 6, 2):
#                 arg_dst = ns.get_arg(i)
#                 arg_src = ns.get_arg(i + 1)
#                 if arg_dst.startswith("%"):
#                     ns.nd.value_num[ns.nd.eval_num(arg_dst)] = ns.nd.eval_num(arg_src)
#                 elif arg_dst.startswith("$"):
#                     ns.nd.value_str[ns.nd.eval_num(arg_dst[1:])] = ns.nd.eval_str(arg_src)
#             ns.make_line_rest(6)


# class Mov4Command(FECommand):
#     def check(self, line):
#         return self.check_command(line, "mov4")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] mov4")
#         if ns.parse_args(True) < 8:
#             ns.error("mov4")
#         else:
#             for i in range(0, 8, 2):
#                 arg_dst = ns.get_arg(i)
#                 arg_src = ns.get_arg(i + 1)
#                 if arg_dst.startswith("%"):
#                     ns.nd.value_num[ns.nd.eval_num(arg_dst)] = ns.nd.eval_num(arg_src)
#                 elif arg_dst.startswith("$"):
#                     ns.nd.value_str[ns.nd.eval_num(arg_dst[1:])] = ns.nd.eval_str(arg_src)
#             ns.make_line_rest(8)


# class Mov5Command(FECommand):
#     def check(self, line):
#         return self.check_command(line, "mov5")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] mov5")
#         if ns.parse_args(True) < 10:
#             ns.error("mov5")
#         else:
#             for i in range(0, 10, 2):
#                 arg_dst = ns.get_arg(i)
#                 arg_src = ns.get_arg(i + 1)
#                 if arg_dst.startswith("%"):
#                     ns.nd.value_num[ns.nd.eval_num(arg_dst)] = ns.nd.eval_num(arg_src)
#                 elif arg_dst.startswith("$"):
#                     ns.nd.value_str[ns.nd.eval_num(arg_dst[1:])] = ns.nd.eval_str(arg_src)
#             ns.make_line_rest(10)


# class Mov6Command(FECommand):
#     def check(self, line):
#         return self.check_command(line, "mov6")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] mov6")
#         if ns.parse_args(True) < 12:
#             ns.error("mov6")
#         else:
#             for i in range(0, 12, 2):
#                 arg_dst = ns.get_arg(i)
#                 arg_src = ns.get_arg(i + 1)
#                 if arg_dst.startswith("%"):
#                     ns.nd.value_num[ns.nd.eval_num(arg_dst)] = ns.nd.eval_num(arg_src)
#                 elif arg_dst.startswith("$"):
#                     ns.nd.value_str[ns.nd.eval_num(arg_dst[1:])] = ns.nd.eval_str(arg_src)
#             ns.make_line_rest(12)


# class Mov7Command(FECommand):
#     def check(self, line):
#         return self.check_command(line, "mov7")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] mov7")
#         if ns.parse_args(True) < 14:
#             ns.error("mov7")
#         else:
#             for i in range(0, 14, 2):
#                 arg_dst = ns.get_arg(i)
#                 arg_src = ns.get_arg(i + 1)
#                 if arg_dst.startswith("%"):
#                     ns.nd.value_num[ns.nd.eval_num(arg_dst)] = ns.nd.eval_num(arg_src)
#                 elif arg_dst.startswith("$"):
#                     ns.nd.value_str[ns.nd.eval_num(arg_dst[1:])] = ns.nd.eval_str(arg_src)
#             ns.make_line_rest(14)


# class Mov8Command(FECommand):
#     def check(self, line):
#         return self.check_command(line, "mov8")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] mov8")
#         if ns.parse_args(True) < 16:
#             ns.error("mov8")
#         else:
#             for i in range(0, 16, 2):
#                 arg_dst = ns.get_arg(i)
#                 arg_src = ns.get_arg(i + 1)
#                 if arg_dst.startswith("%"):
#                     ns.nd.value_num[ns.nd.eval_num(arg_dst)] = ns.nd.eval_num(arg_src)
#                 elif arg_dst.startswith("$"):
#                     ns.nd.value_str[ns.nd.eval_num(arg_dst[1:])] = ns.nd.eval_str(arg_src)
#             ns.make_line_rest(16)








# class BreakCommand(FECommand):
#     def check(self, line):
#         return self.check_command(line, "break")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] break")


# class ForCommand(FECommand):
#     def check(self, line):
#         return self.check_command(line, "for")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] for")


# class NextCommand(FECommand):
#     def check(self, line):
#         return self.check_command(line, "next")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] next")












# class LenCommand(FECommand):
#     def check(self, line):
#         return self.check_command(line, "len")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] len")
#         if ns.parse_args(True) < 2:
#             ns.error("len")
#         else:
#             ns.nd.value_num[ns.nd.eval_num(ns.get_arg(0))] = len(ns.nd.eval_str(ns.get_arg(1)))
#             ns.make_line_rest(2)


# class MidCommand(FECommand):
#     def check(self, line):
#         return self.check_command(line, "mid")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] mid")
#         if ns.parse_args(True) < 4:
#             ns.error("mid")
#         else:
#             s = ns.nd.eval_str(ns.get_arg(1))
#             start = ns.nd.eval_num(ns.get_arg(2))
#             length = ns.nd.eval_num(ns.get_arg(3))
#             ns.nd.value_str[ns.nd.eval_num(ns.get_arg(0)[1:])] = s[start:start + length]
#             ns.make_line_rest(4)


# class GetparamCommand(FECommand):
#     def check(self, line):
#         return self.check_command(line, "getparam")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] getparam")















# class InputCommand(FECommand):
#     def check(self, line):
#         return self.check_command(line, "input")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] input")




# class TextcolorCommand(FECommand):
#     def check(self, line):
#         return self.check_command(line, "textcolor")
#
#     def execute(self):
#         from parser.nscripter import NScripter
#         ns = NScripter.get_instance()
#         ns.debug("[FECommand] textcolor")
#         if ns.parse_args(True) < 1:
#             ns.error("textcolor")
#         else:
#             ns.nd.text_color = ns.nd.eval_color(ns.get_arg(0))
#             ns.make_line_rest(1)










