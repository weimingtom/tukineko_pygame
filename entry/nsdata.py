"""NsData - Global game state data."""
from .nscolor import NsColor
from .nsgosub import NsGosub
from .nsshell import NsShell
from .nssprite import NsSprite
from .nsselect import NsSelect
from .nsbutton import NsButton
from .nstext import NsText


class NsData:
    def __init__(self):
        self.error = None

        # Click state
        self.click = False
        self.click_x = -1
        self.click_y = -1

        # Variables
        self.value_num = [0] * 4096
        self.value_str = [""] * 4096
        self.storage_no = 0

        # Fade
        self.fade_img = [0] * (320 * 240)
        self.fade_mode = True
        self.fade_flag = False
        self.select_state = 0

        # Text
        self.text = NsText(30, 20)
        self.text_visible = True
        self.text_color = NsColor.white

        # Gosub
        self.gosub = [NsGosub() for _ in range(8)]
        self.gosub_pos = 0

        # Labels
        self.label = {}
        self.num_alias = {}
        self.str_alias = {}
        self.effect = {} #[]
        self.fchk = {}
        self.lchk = {}

        # Menu
        self.rmenu = [None] * 6
        self.menu_visible = False

        # Flags
        self.globalon = False
        self.filelog = False
        self.labellog = False

        # Speed
        self.def_speed_low = 20
        self.def_speed_middle = 10
        self.def_speed_high = 0
        self.def_speed = self.def_speed_middle
        self.twin_speed = self.def_speed
        self.autoclick = 0
        self.skip = 0

        # Text window settings
        self.twin_lx = 0
        self.twin_ly = 0
        self.twin_lw = 0
        self.twin_lh = 0
        self.twin_fw = 0
        self.twin_fh = 0
        self.twin_sw = 0
        self.twin_sh = 0
        self.twin_hx = 0
        self.twin_hy = 0
        self.twin_ex = 0
        self.twin_ey = 0
        self.twin_bold = False
        self.twin_shadow = False
        self.twin_color = None
        self.twin_image = None

        # Window effect
        self.win_effect = 0

        # Background
        self.bg_image = None
        self.bg_color = None
        self.bg_effect = 0
        self.bg_alia_w = 0
        self.bg_alia_h = 0

        # Quake
        self.quake_x = 0
        self.quake_y = 0

        # Select
        self.text_sel = -1
        self.sel_skip_flag = False
        self.selnum = -1

        # Button
        self.btn_image = None
        self.btn = []
        self.btn_sel = -1
        self.btn_visible = False

        # Characters
        self.shell = [None] * 3
        self.sprite = [NsSprite() for _ in range(50)]

        # Select options
        self.select = []

        # History
        self.history = [0] * 100
        self.history_pos = 0
        self.history_count = 0
        self.jump_back = 0

        # Rotation
        self.rotate = False

        # Settings (not saved)
        self.effect_blank = 0
        self.cdfadeout = 0
        self.clickstr = None
        self.clickstr_line = 0
        self.select_color_on = None
        self.select_color_off = None
        self.menu_setwindow_fx = 0
        self.menu_setwindow_fy = 0
        self.menu_setwindow_sx = 0
        self.menu_setwindow_sy = 0
        self.menu_setwindow_bold = False
        self.menu_setwindow_shadow = False
        self.menu_setwindow_color = None
        self.menu_select_color_on = None
        self.menu_select_color_off = None
        self.menu_select_color_nosave = None
        self.savename_save = None
        self.savename_load = None
        self.savename_title = None
        self.lookback_color = None
        self.savenumber = 9
        self.default_font = None
        self.caption = None

    def eval_num_alias(self, s):
        if s in self.num_alias:
            return int(self.num_alias[s])
        try:
            return int(s)
        except ValueError:
            return 0

    def eval_num(self, s):
        if s.startswith("%"):
            idx = self.eval_num_alias(s[1:])
            if 0 <= idx < len(self.value_num):
                return self.value_num[idx]
            print(f"Warning: eval_num index out of range: {idx}")
            return 0
        return self.eval_num_alias(s)

    def eval_str_alias(self, s):
        if s in self.str_alias:
            return self.str_alias[s]
        return s

    def eval_str(self, s):
        if s.startswith("$"):
            idx = self.eval_num(s[1:])
            if 0 <= idx < len(self.value_str):
                return self.value_str[idx]
            return ""
        return self.eval_str_alias(s)

    def eval_boolean(self, s):
        return self.eval_num(s) == 1

    def eval_color(self, s):
        if len(s) != 7 or not s.startswith("#"):
            print(f"color value: {s}")
            return None
        try:
            color = int(s[1:], 16) | 0xFF000000
            return NsColor(color)
        except ValueError:
            print(f"color value: {s}")
            return None
