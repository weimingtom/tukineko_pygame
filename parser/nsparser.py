"""NScripter script parser - converted from NSParser.cs"""
import sys
import os
from commands.base import (
    SFCommand, SFECommand, SECommand, VECommand,
    VFECommand, FCommand, ECommand, FECommand
)
import traceback


class NSParser:
    """Parser for NScripter script files."""

    def __init__(self, path="./"):
        self.IS_EXTRACTED = False
        self.read_buff = bytearray(4096)
        self.read_top = 0
        self.read_end = 0
        self.read_pos = 0
        self.raf = None
        self.storage_state = -1
        self.exit_flag = False
        self.path = path
        self.line = None
        self.line_rest = None
        self.line_cont = False
        self.args = []
        self.arg_cont = False

        self.sf_commands = []
        self.sfe_commands = []
        self.se_commands = []
        self.vfe_commands = []
        self.ve_commands = []
        self.f_commands = []
        self.e_commands = []
        self.fe_commands = []

    def init_parser(self):
        """Initialize command lists - to be overridden by subclasses."""
        pass

    def error(self, s):
        #import traceback
        traceback.print_stack()
        print(f"ERROR: {s}", file=sys.stderr)

    def debug(self, s):
        print(s)

    def put_mess(self, s, is_line_cont):
        print(s)

    def run(self):
        self.init_parser()
        self.storage_state = -2
        self.storage_state = -1
        try:
            self.raf = open(self.path, "rb")
        except FileNotFoundError:
            self.error(f"File not found: {self.path}")
            return
        self.storage_state = 0
        self.goto_label("*define")
        self.exit_flag = False
        self.arg_cont = False
        while not self.exit_flag:
            self.exec()
        if self.raf:
            self.raf.close()

    def _read_byte(self):
        """Read one byte from the file, with optional XOR decryption."""
        if self.read_top > self.read_pos or self.read_pos >= self.read_end:
            if self.read_pos == self.read_end:
                self.read_top = self.read_end
                data = self.raf.read(4096)
                if not data:
                    return -1
                self.read_buff = bytearray(data)
                n = len(data)
                self.read_end = self.read_top + n
                # Resize if needed
                if n < 4096:
                    self.read_buff = self.read_buff + bytearray(4096 - n)
            else:
                self.raf.seek(self.read_pos)
                self.read_top = self.read_pos
                data = self.raf.read(4096)
                if not data:
                    return -1
                self.read_buff = bytearray(data)
                n = len(data)
                self.read_end = self.read_top + n
                if n < 4096:
                    self.read_buff = self.read_buff + bytearray(4096 - n)

        if self.read_top <= self.read_pos < self.read_end:
            b = self.read_buff[self.read_pos - self.read_top]
            self.read_pos += 1
            if not self.IS_EXTRACTED:
                b = (b ^ 0x84) & 0xFF
            return b
        return -1

    def get_file_pointer(self):
        return self.read_pos

    def set_file_pointer(self, pos):
        self.read_pos = pos

    def read_line(self):
        """Read one line from the script file."""
        buf = bytearray()
        self.line_cont = False
        if self.line_rest is None:
            self._add_history()
            while True:
                j = self._read_byte()
                if j == -1:
                    break
                if j == 10:  # LF
                    break
                if j == 13:  # CR
                    continue
                buf.append(j)
            k = len(buf)
            # Trim trailing spaces
            while k > 0 and buf[k - 1] in (32, 9):  # space, tab
                k -= 1
            if k > 0 or j != -1:
                try:
                    self.line = bytes(buf[:k]).decode("shift_jis")
                except (UnicodeDecodeError, ValueError):
                    self.line = bytes(buf[:k]).decode("shift_jis", errors="replace")
            else:
                self.line = None
        else:
            self.line = self.line_rest
            print("+005 self.line=", self.line)
            self.line_rest = None
            self.line_cont = True
        return self.line

    def goto_label(self, label):
        if not label.startswith("*"):
            self.error(f"Error Label: {label}")
            return

    def set_ms_rest(self):
        idx = self.line.find(":")
        if idx != -1:
            self.line_rest = self.line[idx + 1:]
            #print("1,line_rest", self.line_rest)

    def get_arg(self, i):
        return self.args[i]

    def get_arg_size(self):
        return len(self.args)

    def eval_num_alias(self, s):
        try:
            return int(s)
        except ValueError:
            return 0

    def eval_num(self, s):
        if s.startswith("%"):
            return 0
        return self.eval_num_alias(s)

    def eval_str_alias(self, s):
        return s

    def eval_str(self, s):
        if s.startswith("$"):
            return ""
        return self.eval_str_alias(s)

    def eval_boolean(self, s):
        return self.eval_num(s) == 1

    @staticmethod
    def check_command(line, cmd):
        if line == cmd:
            return True
        if len(line) > len(cmd) and line.startswith(cmd) and line[len(cmd)] in (" ", "\t"):
            return True
        return False

    def parse_message_command(self):
        j = 0
        for j_ in range(len(self.line)):
            j = j_
            ch = self.line[j_]
            #print("ch: " + str(ch) + ", ord == " + str(ord(ch)) + ", _j == " + str(j_))
            if ord(ch) >= 256 or (j_ > 0 and ch in ("!", "\\")):
                break
            j += 1 #FIXME:TODO: added
        print("j == " + str(j)) 
        if j < len(self.line):
            self.line_rest = self.line[j:]
            self.line = self.line[:j]
            #print("2,line_rest", self.line_rest)
            #print("+004 self.line=", self.line)

    def continue_select(self):
        pass

    def exec(self):
        self.read_line()
        if self.line is None:
            self.exit_flag = True
            return self.storage_state
        if len(self.line) == 0:
            return self.storage_state

        # Strip leading whitespace
        i = 0
        while i < len(self.line) and self.line[i] in (" ", "\t"):
            i += 1
        if i > 0:
            self.line = self.line[i:]
            # print("+003 self.line = ", self.line)

        print("000 self.line:", self.line)
        if self.line.startswith(";"):
            return self.storage_state
        if self.line.startswith("*"):
            self._text_star()
            return self.storage_state
        if self._setting_f(self.line):
            return self.storage_state
        if self._setting_fe(self.line):
            return self.storage_state
        if self._setting_e(self.line):
            return self.storage_state
        if self._visual_e(self.line):
            return self.storage_state
        if self._visual_fe(self.line):
            return self.storage_state
        if self._exec_f(self.line):
            return self.storage_state
        if self._exec_e(self.line):
            return self.storage_state
        if self._exec_fe(self.line):
            return self.storage_state
        if self.line.startswith("\\"):
            self.parse_message_command()
            self._text_page()
            return self.storage_state
        if self.line.startswith("!sd"):
            print("000 self.line after !sd:", self.line)
            self.parse_message_command()
            self._text_sd()
            return self.storage_state
        if self.line.startswith("!w"):
            self.parse_message_command()
            self._text_w()
            return self.storage_state
        if self.line.startswith("#"):
            self.parse_message_command()
            self._text_sharp()
            return self.storage_state
        if self.line.startswith("~"):
            self.parse_message_command()
            self._text_tilde()
            return self.storage_state

        print("001 self.line:", self.line)
        str1 = self.eval_str(self.line)
        if len(str1) > 0 and ord(str1[0]) < 256:
            self.error(f"Warning: {str1}")
            return self.storage_state

        # Process text with variable substitution
        result = list(str1)
        i = 0
        while i < len(result):
            ch = result[i]
            if ch in ("_", "@", "%") or ch.isdigit():
                result.pop(i)
            elif ch == "$":
                j = i + 1
                while j < len(result) and ord(result[j]) < 256:
                    j += 1
                var_val = self.eval_str("".join(result[i:j]))
                result[i:j] = list(var_val)
                i += len(var_val)
            elif ord(ch) < 256:
                self.line_rest = "".join(result[i:])
                #print("3,line_rest", self.line_rest)
                result = result[:i]
                break
            else:
                i += 1

        self._text_show("".join(result))
        return self.storage_state

    def make_line_rest(self, count):
        if count >= self.get_arg_size():
            return
        j = 0
        for i in range(count):
            j = self.line.find(self.get_arg(i), j) + len(self.get_arg(i))
        j = self.line.find(self.get_arg(count), j)
        #traceback.print_stack()
        print("make_line_rest.find", "|", self.line, "|", self.get_arg(count), "|", j)
        if j >= 0:
            self.line_rest = self.line[j:]
            print("4,line_rest", self.line_rest)

    def _setting_f(self, line):
        for cmd in self.sf_commands:
            if cmd.check(line):
                cmd.execute()
                return True
        return False

    def _setting_fe(self, line):
        for cmd in self.sfe_commands:
            if cmd.check(line):
                cmd.execute()
                return True
        return False

    def _setting_e(self, line):
        for cmd in self.se_commands:
            if cmd.check(line):
                cmd.execute()
                return True
        return False

    def _visual_e(self, line):
        for cmd in self.ve_commands:
            if cmd.check(line):
                cmd.execute()
                return True
        return False

    def _visual_fe(self, line):
        for cmd in self.vfe_commands:
            if cmd.check(line):
                cmd.execute()
                return True
        return False

    def _exec_f(self, line):
        for cmd in self.f_commands:
            if cmd.check(line):
                cmd.execute()
                return True
        return False

    def _exec_e(self, line):
        for cmd in self.e_commands:
            if cmd.check(line):
                cmd.execute()
                return True
        return False

    def _exec_fe(self, line):
        for cmd in self.fe_commands:
            if cmd.check(line):
                cmd.execute()
                return True
        return False

    def parse_args(self, skip_cmd):
        """Parse arguments from the current line."""
        self.args = []
        i = 0
        if skip_cmd:
            while i < len(self.line) and self.line[i] not in (" ", "\t"):
                i += 1
        while True:
            while i < len(self.line) and self.line[i] in (" ", "\t"):
                i += 1
            if i >= len(self.line):
                break
            if self.line[i] == '"':
                i += 1
                j = i
                while j < len(self.line) and self.line[j] != '"':
                    j += 1
                self.args.append(self.line[i:j])
                j += 1
            else:
                j = i + 1
                while j < len(self.line):
                    k = ord(self.line[j])
                    if self.line[j] in (" ", "\t", ",", ":", ";", "\\"):
                        break
                    if k >= 256:
                        break
                    j += 1
                if j < len(self.line) and self.line[i] == "&" and self.line[j] == "&":
                    j += 1
                self.args.append(self.line[i:j])

            while j < len(self.line) and self.line[j] in (" ", "\t"):
                j += 1

            self.arg_cont = False
            if j < len(self.line):
                k = ord(self.line[j])
                if self.line[j] == ":":
                    self.line_rest = self.line[j + 1:]
                    #print("5,line_rest", self.line_rest)
                    break
                if k > 255:
                    self.line_rest = self.line[j:]
                    #print("6,line_rest", self.line_rest)
                    break
                if k == 59:  # ;
                    break
                if k == 44:  # ,
                    self.arg_cont = True
                    j += 1
            i = j
            if i >= len(self.line):
                break

        return len(self.args)

    def _text_star(self):
        pass

    def _text_page(self):
        pass

    def _text_sd(self):
        pass

    def _text_w(self):
        pass

    def _text_sharp(self):
        pass

    def _text_tilde(self):
        pass

    def _text_show(self, text):
        if len(text) > 0:
            self.put_mess(text, self.line_cont)

    def _add_history(self):
        pass
