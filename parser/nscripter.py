"""NScripter core class - converted from NScripter.cs"""
import io
import os
import sys
import struct
import time
from parser.nsparser import NSParser
from entry.nsdata import NsData
from entry.nstext import NsText
from entry.nscolor import NsColor
from entry.nsshell import NsShell
from entry.nsselect import NsSelect
from entry.nsbutton import NsButton
from entry.nssprite import NsSprite
from globals.nsvaluestorage import NsValueStorage


class NScripter(NSParser):
    _instance = None

    @classmethod
    def get_instance(cls):
        return cls._instance

    def __init__(self, tn, nd, path="./"):
        super().__init__(path)
        NScripter._instance = self
        self.tn = tn
        self.nd = nd

    def init_parser(self):
        """Initialize all command lists."""
        from commands.e_commands import (
            BtnCommand, BtndefCommand, Btnwait2Command, BtnwaitCommand,
            ClickCommand, ClickposCommand, DefineresetCommand, DelayCommand,
            GettimerCommand, InputstrCommand, LookbackflushCommand, ResetCommand, 
            ResettimerCommand, RmodeCommand,
            SelectCommand, SelgosubCommand, SelnumCommand, 
            SystemcallCommand, TextspeedCommand,
            TrapCommand, WaitCommand, WaittimerCommand
        )
        from commands.f_commands import (
            GameCommand, IntlimitCommand, SavenumberCommand 
        )
        from commands.fe_commands import (
            AddCommand, AtoiCommand, CmpCommand,
            DateCommand, DecCommand, DivCommand,   
            EndCommand, GetiniCommand, GetregCommand,
            GosubCommand, GotoCommand, IfCommand, 
            IncCommand, ItoaCommand,
            JumpbCommand, JumpfCommand,
            LoadgameCommand, ModCommand, MovCommand,
            MulCommand, NotifCommand, ReturnCommand,
            Rnd2Command, RndCommand, 
            SavegameCommand, SaveoffCommand, SaveonCommand, 
            SkipCommand, SubCommand, TimeCommand  
        )
        from commands.se_commands import (
            AbssetcursorCommand, SetcursorCommand, SetwindowCommand
        )
        from commands.sf_commands import (
            ArcCommand, BgaliaCommand, CdfadeoutCommand, 
            ClickstrCommand, ClickvoiceCommand, DefaultfontCommand, 
            DefSpeedCommand, DsoundCommand, EffectblankCommand,
            EffectCommand, FilelogCommand, GlobalonCommand, 
            HumanzCommand, KillmenuCommand, LabellogCommand,
            LookbackbuttonCommand, LookbackcolorCommand, LookbackvoiceCommand, 
            MenuselectcolorCommand, MenuselectvoiceCommand, MenusetwindowCommand, 
            NsaCommand, NumaliasCommand, RlookbackCommand, 
            RmenuCommand, RoffCommand, SavenameCommand,
            SelectcolorCommand, SelectvoiceCommand, SoundpressplginCommand, 
            SpiCommand, StraliasCommand, TransmodeCommand, 
            UnderlineCommand, VersionstrCommand
        )
        from commands.sfe_commands import (
            CaptionCommand, GetversionCommand,
            MousecursorCommand, WindoweffectCommand
        )
        from commands.ve_commands import (
            AutoclickCommand, AviCommand, BgCommand, 
            BltCommand, BrCommand, ClCommand, 
            CspCommand, DwaveCommand, DwaveloopCommand,
            DwavestopCommand, ErasetextwindowCommand, LdCommand, 
            LocateCommand, LspCommand, LsphCommand,
            MenuclickdefCommand, MenuclickpageCommand, MenuFullCommand, 
            MenuwindowCommand, MonocroCommand, Mp3Command,
            Mp3loopCommand, MspCommand, NegaCommand,
            OfscpyCommand, PlayCommand, PlayonceCommand,
            PlaystopCommand, PrintCommand, PuttextCommand, 
            QuakexCommand, QuakeyCommand, StopCommand,    
            TalCommand, TextclearCommand, TextoffCommand,
            TextonCommand, VspCommand, WaveCommand,
            WaveloopCommand, WavestopCommand
        )
        from commands.vfe_commands import MesboxCommand

        self.e_commands = [
            BtnCommand(), BtndefCommand(), Btnwait2Command(), BtnwaitCommand(),
            ClickCommand(), ClickposCommand(), DefineresetCommand(), DelayCommand(),
            GettimerCommand(), InputstrCommand(), LookbackflushCommand(), ResetCommand(), 
            ResettimerCommand(), RmodeCommand(), 
            SelectCommand(), SelgosubCommand(), SelnumCommand(), 
            SystemcallCommand(), TextspeedCommand(), 
            TrapCommand(), WaitCommand(), WaittimerCommand()
        ]
        self.f_commands = [
            GameCommand(), IntlimitCommand(), SavenumberCommand()
        ]
        self.fe_commands = [
            AddCommand(), AtoiCommand(), CmpCommand(),
            DateCommand(), DecCommand(), DivCommand(),   
            EndCommand(), GetiniCommand(), GetregCommand(),
            GosubCommand(), GotoCommand(), IfCommand(), 
            IncCommand(), ItoaCommand(),
            JumpbCommand(), JumpfCommand(),
            LoadgameCommand(), ModCommand(), MovCommand(),
            MulCommand(), NotifCommand(), ReturnCommand(),
            Rnd2Command(), RndCommand(), 
            SavegameCommand(), SaveoffCommand(), SaveonCommand(), 
            SkipCommand(), SubCommand(), TimeCommand()  
        ]
        self.se_commands = [
            AbssetcursorCommand(), SetcursorCommand(), SetwindowCommand()
        ]
        self.sf_commands = [
            ArcCommand(), BgaliaCommand(), CdfadeoutCommand(), 
            ClickstrCommand(), ClickvoiceCommand(), DefaultfontCommand(), 
            DefSpeedCommand(), DsoundCommand(), EffectblankCommand(),
            EffectCommand(), FilelogCommand(), GlobalonCommand(), 
            HumanzCommand(), KillmenuCommand(), LabellogCommand(),
            LookbackbuttonCommand(), LookbackcolorCommand(), LookbackvoiceCommand(), 
            MenuselectcolorCommand(), MenuselectvoiceCommand(), MenusetwindowCommand(), 
            NsaCommand(), NumaliasCommand(), RlookbackCommand(), 
            RmenuCommand(), RoffCommand(), SavenameCommand(),
            SelectcolorCommand(), SelectvoiceCommand(), SoundpressplginCommand(), 
            SpiCommand(), StraliasCommand(), TransmodeCommand(), 
            UnderlineCommand(), VersionstrCommand()
        ]
        self.sfe_commands = [
            CaptionCommand(), GetversionCommand(),
            MousecursorCommand(), WindoweffectCommand()
        ]
        self.ve_commands = [
            AutoclickCommand(), AviCommand(), BgCommand(), 
            BltCommand(), BrCommand(), ClCommand(), 
            CspCommand(), DwaveCommand(), DwaveloopCommand(),
            DwavestopCommand(), ErasetextwindowCommand(), LdCommand(), 
            LocateCommand(), LspCommand(), LsphCommand(),
            MenuclickdefCommand(), MenuclickpageCommand(), MenuFullCommand(), 
            MenuwindowCommand(), MonocroCommand(), Mp3Command(),
            Mp3loopCommand(), MspCommand(), NegaCommand(),
            OfscpyCommand(), PlayCommand(), PlayonceCommand(),
            PlaystopCommand(), PrintCommand(), PuttextCommand(), 
            QuakexCommand(), QuakeyCommand(), StopCommand(),    
            TalCommand(), TextclearCommand(), TextoffCommand(),
            TextonCommand(), VspCommand(), WaveCommand(),
            WaveloopCommand(), WavestopCommand()
        ]
        self.vfe_commands = [MesboxCommand()]

    def run(self):
        """Main run loop - overridden from NSParser."""
        self.init_parser()
        print("self.path", self.path)
        bool1 = self.tn.set_image_cache(self.path + "MOON.PNG")
        bool2 = self.tn.set_image_cache(self.path + "PLUS.PNG")
        bool3 = self.tn.set_image_cache(self.path + "KAGETU.PNG")

        print(f"INFO: check MOON.PNG={bool1}, PLUS.PNG={bool2}, KAGETU.PNG={bool3}")

        self.storage_state = -2
        self.tn.paint_f()
        while not self.exit_flag:
            if self.nd.click:
                self.nd.click = False
                if 140 <= self.nd.click_y < 340:
                    if bool1 and 10 <= self.nd.click_x < 210:
                        self.path += "MOON" + os.sep
                        break
                    if bool2 and 220 <= self.nd.click_x < 420:
                        self.path += "PLUS" + os.sep
                        break
                    if bool3 and 430 <= self.nd.click_x < 630:
                        self.path += "KAGETU" + os.sep
                        break
            time.sleep(0.1)

        if self.exit_flag:
            sys.exit(0)

        self.storage_state = -1
        self.tn.paint_f()
        nscript_path = self.path + "NSCRIPT.DAT"
        if not os.path.exists(nscript_path):
            print(f"Error: {nscript_path} not found")
            self.error(f"File not found: {nscript_path}")
            self._destructor()
            sys.exit(1)
        try:
            self.raf = open(nscript_path, "rb")
            label_path = self.path + "LABEL.DAT"
            if not os.path.exists(label_path):
                with open(label_path, "wb") as f:
                    self.line = self.read_line()
                    while self.line is not None:
                        i = 0
                        while i < len(self.line) and self.line[i] not in (" ", "\t"):
                            i += 1
                        if i > 0:
                            self.line = self.line[i:]
                        if self.line.startswith("*"):
                            j = self.get_file_pointer()
                            label_name = self.line[1:]
                            self.nd.label[label_name] = j
                            data = label_name.encode("utf-8")
                            f.write(bytes([len(data)]))
                            f.write(data)
                            f.write(struct.pack("<i", j))
                        self.line = self.read_line()
            else:
                with open(label_path, "rb") as f:
                    while True:
                        name_len = f.read(1)
                        if not name_len:
                            break
                        n = name_len[0]
                        name_data = f.read(n)
                        if len(name_data) < n:
                            break
                        label_name = name_data.decode("utf-8", errors="replace")
                        pos_data = f.read(4)
                        if len(pos_data) < 4:
                            break
                        pos = struct.unpack("<i", pos_data)[0]
                        self.nd.label[label_name] = pos
        except Exception as e:
            print(f"Error: LABEL.DAT {e}")
            sys.exit(1)

        self.storage_state = 0
        try:
            self.goto_label("*define")
            self.exit_flag = False
            while not self.exit_flag:
                result = self.exec()
                if result == 1:
                    self._save_local_data()
                elif result == 2:
                    self._load_local_data()
                if self.nd.error is not None:
                    self.tn.repaint()
                    while True:
                        time.sleep(1)
        except Exception:
            self.error("Error: Read Script")
            raise

        self._destructor()
        sys.exit(0)

    def _destructor(self):
        if self.nd.globalon:
            self._save_global_data()
        if self.nd.filelog:
            self._save_log_data(self.path + "NSCRFLOG.DAT", self.nd.fchk)
        if self.nd.labellog:
            self._save_log_data(self.path + "NSCRLLOG.DAT", self.nd.lchk)
        if self.raf:
            try:
                self.raf.close()
            except Exception:
                pass
        self.tn.timer_exit()

    def click(self, x, y):
        if self.nd.text_visible:
            self.nd.click = True
            self.nd.click_x = x
            self.nd.click_y = y
        else:
            self.nd.text_visible = True
            self.tn.paint_b()

    def goto_label(self, label):
        if not label.startswith("*"):
            self.error(f"Error Label:{label}")
            return
        name = label[1:]
        if name not in self.nd.label:
            self.error(f"Error Label:{label}")
            return
        self.set_file_pointer(self.nd.label[name])
        self.nd.history_pos = 0
        self.nd.history_count = 0
        self.line_rest = None

    def _add_history(self):
        self.nd.history[self.nd.history_pos] = self.get_file_pointer()
        self.nd.history_pos = (self.nd.history_pos + 1) % 100
        self.nd.history_count += 1

    def back_history(self, count):
        if self.nd.history_pos >= count + 1:
            self.nd.history_pos -= count + 1
        else:
            self.nd.history_pos = (self.nd.history_pos - (count + 1) + 100)
        self.set_file_pointer(self.nd.history[self.nd.history_pos])
        self.nd.history_pos = 0
        self.nd.history_count = 0
        self.line_rest = None

    def continue_select(self):
        super().continue_select()
        if self.nd.select_state == 1:
            self.tn.newpage(True)
        elif self.nd.select_state == 2:
            self.select_wait()

    def select_wait(self):
        self.nd.select_state = 2
        self.nd.click = False
        while True:
            if self.storage_state != 0:
                return
            if self.nd.click:
                self.nd.click = False
                self.nd.text_sel = -1
                for i in range(len(self.nd.select)):
                    sel = self.nd.select[i]
                    j = self.nd.twin_ly + sel.y * (self.nd.twin_fh + self.nd.twin_sh)
                    if j > self.nd.click_y or self.nd.click_y >= j + sel.height * (self.nd.twin_fh + self.nd.twin_sh):
                        continue
                    self.nd.text_sel = i
                    break

                if self.nd.text_sel == -1:
                    for sel in self.nd.select:
                        sel.selected = False
                        for k in range(sel.height):
                            self.nd.text.set_attr(sel.y + k, False)
                else:
                    sel1 = self.nd.select[self.nd.text_sel]
                    if sel1.selected:
                        break
                    for sel in self.nd.select:
                        sel.selected = False
                        for k in range(sel.height):
                            self.nd.text.set_attr(sel.y + k, False)
                    sel1.selected = True
                    for k in range(sel1.height):
                        self.nd.text.set_attr(sel1.y + k, True)

                if not self.nd.fade_flag:
                    self.tn.paint_b()
                else:
                    self.tn.paint_f()
            time.sleep(0.1)

        try:
            if self.nd.selnum != -1:
                self.nd.value_num[self.nd.selnum] = int(sel1.label)
                self.nd.selnum = -1
                self.tn.newpage(False)
            else:
                if not self.nd.sel_skip_flag:
                    self.nd.gosub[self.nd.gosub_pos].retpos = self.get_file_pointer()
                    self.nd.gosub[self.nd.gosub_pos].rest = self.line_rest
                    self.nd.gosub_pos += 1
                self.tn.newpage(False)
                self.goto_label(sel1.label)
        except Exception:
            self.error("select|selgosub|selnum")

    def error(self, s):
        super().error(s)
        self.nd.error = s

    def _text_star(self):
        if self.nd.labellog:
            name = self.line[1:].upper()
            if name not in self.nd.lchk:
                self.nd.lchk[name] = 1

    def _text_page(self):
        self.tn.put_mess(self.nd.text, "▼", self.nd.text_color, True, True)
        if not self.nd.fade_flag:
            self.tn.paint_b()
        else:
            self.tn.paint_f()
        self.tn.newpage(True)

    def _text_sd(self):
        self.nd.twin_speed = self.nd.def_speed

    def _text_w(self):
        if not self.nd.fade_flag:
            self.tn.paint_b()
        else:
            self.tn.paint_f()
        try:
            wait_ms = int(self.line[2:]) if len(self.line) > 2 else 0
        except ValueError:
            wait_ms = 0
        self.tn.wait(wait_ms, False)

    def _text_sharp(self):
        if len(self.line) >= 7:
            self.nd.text_color = self.nd.eval_color(self.line[0:7])

    def _text_tilde(self):
        self.nd.jump_back = self.get_file_pointer()

    def eval_str(self, s):
        return self.nd.eval_str(s)

    def _text_show(self, text):
        if len(text) > 0:
            self.tn.put_mess(self.nd.text, text, self.nd.text_color, True, self.line_cont)
            print(text)
        if not self.nd.fade_flag:
            self.tn.paint_b()
        else:
            self.tn.paint_f()

    # Save/Load methods
    def save(self, s):
        if self.nd.rmenu[2] is not None:
            self.storage_state = 1
            self.nd.storage_no = int(s[len(self.nd.savename_title):len(self.nd.savename_title) + 2])
            self.nd.menu_visible = False

    def load(self, s):
        if len(self.nd.rmenu) > 3 and self.nd.rmenu[3] is not None:
            self.storage_state = 2
            self.nd.storage_no = int(s[len(self.nd.savename_title):len(self.nd.savename_title) + 2])
            self.nd.menu_visible = False

    def menu3(self, s):
        if len(self.nd.rmenu) > 5 and self.nd.rmenu[5] is not None and s == self.nd.rmenu[5]:
            self.nd.text_visible = False
            self.tn.paint_b()
            self.nd.menu_visible = False

    def _load_global_data(self):
        try:
            filepath = self.path + "GLOVAL.SAV"
            data = None
            if os.path.exists(filepath):
                with open(filepath, "rb") as f:
                    data = f.read()
            if data is not None:
                NsValueStorage.load_from_bytes(data, self.nd.value_num, self.nd.value_str, 200, 4095)
        except Exception:
            self.error("load-gloval: IOException")

    def _save_global_data(self):
        try:
            data = NsValueStorage.save_to_bytes(self.nd.value_num, self.nd.value_str, 200, 4095)
            with open(self.path + "GLOVAL.SAV", "wb") as f:
                f.write(data)
        except Exception:
            self.error("save-global: IOException")

    @staticmethod
    def _load_log_data(filepath, dictionary):
        try:
            with open(filepath, "rb") as f:
                data = f.read()
            i = 0
            # Read count (until newline)
            count_str = b""
            while i < len(data) and data[i] != 10:
                count_str += bytes([data[i]])
                i += 1
            i += 1  # skip newline
            count = int(count_str.decode())
            for _ in range(count):
                if data[i] != 34:  # "
                    break
                i += 1
                name_bytes = bytearray()
                while i < len(data) and data[i] != 34:
                    b = data[i] ^ 0x84
                    name_bytes.append(b & 0xFF)
                    i += 1
                i += 1  # skip closing "
                name = name_bytes.decode("utf-8", errors="replace")
                dictionary[name] = 1
        except Exception:
            print(f"error: read {filepath}")

    @staticmethod
    def _save_log_data(filepath, dictionary):
        try:
            with open(filepath, "wb") as f:
                f.write(str(len(dictionary)).encode("utf-8"))
                f.write(b"\n")
                for key in dictionary:
                    data = key.encode("utf-8")
                    xored = bytes(b ^ 0x84 for b in data)
                    f.write(b'"')
                    f.write(xored)
                    f.write(b'"')
        except Exception:
            print(f"error: write {filepath}")

    def load_local_data(self, filename):
        self.tn.paint_f()
        filepath = self.path + filename
        if not os.path.exists(filepath):
            self.storage_state = 0
            self.tn.paint_b()
            self.continue_select()
            return
        try:
            with open(filepath, "rb") as f:
                data = f.read()
            import io
            stream = io.BytesIO(data)
            # Read file pointer position
            pos_data = stream.read(4)
            pos = struct.unpack("<i", pos_data)[0]
            self.set_file_pointer(pos)
            # Load value storage
            remaining = stream.read()
            NsValueStorage.load_from_bytes(remaining, self.nd.value_num, self.nd.value_str, 0, 199)
            # Reset text
            self.nd.text.cls()
            self.nd.text_visible = True
        except Exception as e:
            print(f"Error loading: {e}")
        self.storage_state = 0
        self.tn.paint_b()

    def _load_local_data(self):
        self.load_local_data(f"SAVE{self.nd.storage_no}.DAT")
        self.continue_select()

    def save_local_data(self, filename):
        self.tn.paint_f()
        if self.nd.globalon:
            self._save_global_data()
        if self.nd.filelog:
            self._save_log_data(self.path + "NSCRFLOG.DAT", self.nd.fchk)
        if self.nd.labellog:
            self._save_log_data(self.path + "NSCRLLOG.DAT", self.nd.lchk)
        try:
            buf = io.BytesIO()
            pos = self.get_file_pointer()
            buf.write(struct.pack("<i", pos))
            vs_data = NsValueStorage.save_to_bytes(self.nd.value_num, self.nd.value_str, 0, 199)
            buf.write(vs_data)
            with open(self.path + filename, "wb") as f:
                f.write(buf.getvalue())
        except Exception as e:
            print(f"Error saving: {e}")
        self.storage_state = 0
        self.tn.paint_b()

    def _save_local_data(self):
        self.save_local_data(f"SAVE{self.nd.storage_no}.DAT")
        self.tn.make_menu(self.nd.savenumber, self.path, self.nd.savename_title)
        self.continue_select()
