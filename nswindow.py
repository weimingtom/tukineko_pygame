"""NsWindow - Pygame rendering window - converted from NsWindow.cs"""
import sys
import os
import time
import threading
import pygame
from entry.nscolor import NsColor
from entry.nstext import NsText
from globals.nsimagecache import NsImageCache
from globals.nsresource import NsResource
from globals.nstimer import NsTimer
from globals.nsthread import NsThread
from globals.nsvaluestorage import NsValueStorage


class NsWindow:
    """Pygame-based window for NScripter visual novel engine."""

    SCREEN_W = 640
    SCREEN_H = 480
    INTERNAL_W = 320
    INTERNAL_H = 240

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.SCREEN_W, self.SCREEN_H))
        pygame.display.set_caption("NScripter - Pygame")

        self.nd = None  # NsData, set later
        self.ns = None  # NScripter, set later

        # Double-buffered surfaces (only accessed from main thread)
        self.back_surface = pygame.Surface((self.INTERNAL_W, self.INTERNAL_H))
        self.front_surface = pygame.Surface((self.INTERNAL_W, self.INTERNAL_H))
        self.back_surface.fill((0, 0, 0))
        self.front_surface.fill((0, 0, 0))

        # Font
        self.font = None
        self._init_font()

        # Timer
        self.timer = NsTimer()

        # Menu
        self.menu_save_label = ""
        self.menu_load_label = ""

        # Menu items
        self.menu_items = []
        self.menu_visible = False

        # Thread
        self.thd = None

        # Render request queue: "paint_b", "paint_f", "repaint"
        # Instead of calling pygame directly from sub-thread,
        # we set a flag that the main loop checks
        self._render_flag = None  # None, "paint_b", "paint_f"
        self._render_lock = threading.Lock()

        # Click event from main thread to sub-thread
        self._click_event = threading.Event()

    def _init_font(self):
        """Initialize font, try Japanese-capable fonts first."""
        font_names = [
            "msgothic", "ms gothic", "meiryo", "yugothic",
            "hiragino sans", "noto sans cjk jp", "noto sans jp",
            "droid sans japanese", "vlgothic", "ipagothic",
        ]
        for name in font_names:
            try:
                self.font = pygame.font.SysFont(name, 12)
                test_surf = self.font.render("テスト", True, (255, 255, 255))
                if test_surf.get_width() > 10:
                    return
            except Exception:
                continue
        self.font = pygame.font.SysFont(None, 14)

    def init(self, nd, path="./"):
        """Initialize with NsData and create NScripter."""
        self.nd = nd
        NsImageCache.init(self)
        NsResource.init_log(nd.fchk)
        self.paint_f()

        from parser.nscripter import NScripter
        self.ns = NScripter(self, nd, path)

        self.thd = NsThread(self.ns)
        self.thd.start()

    def request_render(self, mode):
        """Thread-safe: request a render from the main thread.

        mode: "paint_b" or "paint_f"
        Called from the NScripter sub-thread.
        """
        with self._render_lock:
            self._render_flag = mode
        # Wake up main thread to process the render
        self._click_event.set()

    def process_render_request(self):
        """Called from main thread to process pending render requests."""
        with self._render_lock:
            flag = self._render_flag
            self._render_flag = None
        if flag == "paint_b":
            self._do_paint_b()
        elif flag == "paint_f":
            self._do_paint_f()

    def paint_b(self):
        """Request paint_b - can be called from any thread."""
        if threading.current_thread() is not threading.main_thread():
            self.request_render("paint_b")
            # Wait a bit for the render to complete
            time.sleep(0.02)
        else:
            self._do_paint_b()

    def paint_f(self):
        """Request paint_f - can be called from any thread."""
        if threading.current_thread() is not threading.main_thread():
            self.request_render("paint_f")
            time.sleep(0.02)
        else:
            self._do_paint_f()

    def _do_paint_b(self):
        """Paint back buffer - game scene rendering. Main thread only."""
        print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>_do_paint_b 1")
        if self.nd is None:
            return
        self.back_surface.fill((0, 0, 0))

        # Draw background
        print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>_do_paint_b 2")
        if self.nd.bg_color is not None:
            color = self.nd.bg_color.to_tuple()
            self.back_surface.fill(color)
        elif self.nd.bg_image is not None:
            print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>_do_paint_b 3")
            img = NsImageCache.get(self.nd.bg_image)
            if img is not None:
                ox = 0
                oy = 0
                if self.nd.quake_x != 0:
                    ox = 16 - (self.nd.quake_x & 1) * 32
                if self.nd.quake_y != 0:
                    oy = 16 - (self.nd.quake_y & 1) * 32
                self.draw_image(self.back_surface, img, ox, oy, 1)

        # Draw buttons (highlight)
        if self.nd.btn_visible and self.nd.btn_sel != -1 and self.nd.btn_sel < len(self.nd.btn):
            btn = self.nd.btn[self.nd.btn_sel]
            btn_img = NsImageCache.get(self.nd.btn_image)
            if btn_img is not None:
                clip_rect = pygame.Rect(btn.x >> 1, btn.y >> 1, btn.width >> 1, btn.height >> 1)
                src_rect = pygame.Rect(btn.u >> 1, btn.v >> 1, btn.width >> 1, btn.height >> 1)
                try:
                    temp = btn_img.subsurface(src_rect)
                    self.draw_image(self.back_surface, temp, clip_rect.topleft[0], clip_rect.topleft[1], 0)
                except ValueError:
                    pass

        # Draw characters (shells)
        for j in range(3):
            if self.nd.shell[j] is not None:
                if j == 0:
                    x = 80 - (self.nd.shell[j].width >> 1)
                elif j == 2:
                    x = 240 - (self.nd.shell[j].width >> 1)
                else:
                    x = 160 - (self.nd.shell[j].width >> 1)
                img = NsImageCache.get(self.nd.shell[j].image)
                if img is not None:
                    self.draw_image(self.back_surface, img, x, 240 - self.nd.shell[j].height, 0)

        # Draw sprites
        for j in range(50):
            sp = self.nd.sprite[j]
            if sp.visible and sp.image is not None:
                img = NsImageCache.get(sp.image)
                if img is not None:
                    self.draw_image(self.back_surface, img, sp.x >> 1, sp.y >> 1, 0)

        # Fade mode
        if self.nd.fade_mode and self.nd.text_visible and self.nd.text is not None and self.nd.text.get_y() != 0:
            self.nd.fade_flag = True
        else:
            self.nd.fade_flag = False

        self._do_paint_f()

    def _do_paint_f(self):
        """Paint front buffer - composite display. Main thread only."""
        if self.ns is not None and self.ns.storage_state != 0:
            self.front_surface.fill((0, 0, 0))
            if self.ns.storage_state == -2:
                for name, x_off in [("MOON.PNG", 5), ("PLUS.PNG", 110), ("KAGETU.PNG", 215)]:
                    img = NsImageCache.get(self.ns.path + name)
                    if img is not None:
                        self.draw_image(self.front_surface, img, x_off, 70, 0)
                    else:
                        pygame.draw.rect(self.front_surface, (255, 255, 255), (x_off, 70, 100, 100), 1)
            elif self.ns.storage_state == -1:
                self._draw_text("初期化中", 140, 100, (255, 255, 255))
            elif self.ns.storage_state == 1:
                self._draw_text("保存中", 140, 100, (255, 255, 255))
            elif self.ns.storage_state == 2:
                self._draw_text("読出中", 140, 100, (255, 255, 255))
            elif self.ns.storage_state == 3:
                self._draw_text("終了中", 140, 100, (255, 255, 255))
        else:
            self.draw_image(self.front_surface, self.back_surface, 0, 0, 0)
            if self.nd is not None and self.nd.text is not None and self.nd.text_visible:
                self._draw_text_window()

        # Draw error if any
        if self.nd is not None and self.nd.error is not None:
            self._draw_text(self.nd.error, 17, 17, (0, 0, 0))
            self._draw_text(self.nd.error, 16, 16, (255, 255, 255))

        self._repaint()

    def _draw_text_window(self):
        """Draw text messages in the window."""
        if self.nd is None or self.nd.text is None:
            return
        x = self.nd.twin_lx
        y = self.nd.twin_ly + self.nd.twin_fh
        for k in range(self.nd.text.get_y()):
            msg = self.nd.text.get_mess(k)
            if not msg:
                y += self.nd.twin_fh + self.nd.twin_sh
                continue
            # Shadow
            if self.nd.twin_shadow:
                color = (0, 0, 0)
                self._draw_string(msg, x + 1, y + 1, color, self.nd.twin_fw + self.nd.twin_sw)
                if self.nd.twin_bold:
                    self._draw_string(msg, x + 2, y + 1, color, self.nd.twin_fw + self.nd.twin_sw)
            # Text
            if self.nd.text.get_attr(k):
                color = self.nd.text.get_color(k)
                if color is not None:
                    color = color.to_tuple()
                else:
                    color = (255, 255, 255)
            else:
                color = (144, 144, 144)
            self._draw_string(msg, x, y, color, self.nd.twin_fw + self.nd.twin_sw)
            if self.nd.twin_bold:
                self._draw_string(msg, x + 1, y, color, self.nd.twin_fw + self.nd.twin_sw)
            y += self.nd.twin_fh + self.nd.twin_sh

    def _draw_string(self, text, x, y, color, char_width):
        """Draw a string character by character with fixed width."""
        if not text:
            return
        ax = x // 2
        ay = y // 2
        aw = max(char_width // 2, 6)
        for i, ch in enumerate(text):
            try:
                surf = self.font.render(ch, True, color)
                cx = ax + aw * i + (aw - surf.get_width()) // 2
                cy = ay - surf.get_height() // 2
                self.draw_image(self.front_surface, surf, cx, cy, 0)
            except Exception:
                pass

    def _draw_text(self, text, x, y, color):
        """Draw simple text on the front surface."""
        if not text:
            return
        try:
            surf = self.font.render(text, True, color)
            self.draw_image(self.front_surface, surf, x, y, 0)
        except Exception:
            pass

    def _repaint(self):
        """Scale internal surface to screen and update display."""
        scaled = pygame.transform.scale(self.front_surface, (self.SCREEN_W, self.SCREEN_H))
        self.draw_image(self.screen, scaled, 0, 0, 0)
        pygame.display.flip()

    def repaint(self):
        """Force repaint."""
        if threading.current_thread() is not threading.main_thread():
            self.request_render("paint_f")
            time.sleep(0.02)
        else:
            self._repaint()

    def put_mess(self, nt, mess, color, param_bool1, line_cont):
        """Put message text into NsText buffer."""
        if not line_cont:
            text = mess
        else:
            if nt.cur_y > 0:
                nt.cur_y -= 1
            text = (nt.mess[nt.cur_y] or "") + mess
            nt.mess[nt.cur_y] = ""

        j = len(text)
        if j == 0:
            nt.mess[nt.cur_y] = ""
            nt.color[nt.cur_y] = color
            nt.attr[nt.cur_y] = param_bool1
            nt.cur_y += 1
            return 1

        i = 0
        for k in range(0, len(text), nt.width):
            if nt.cur_y >= nt.height - 1:
                nt.mess[nt.cur_y - 1] += "▼"
                if not self.nd.fade_flag:
                    self.paint_b()
                else:
                    self.paint_f()
                self.newpage(True)
            end = min(k + nt.width, len(text))
            # Handle kinsoku (line breaking rules for Japanese)
            if end < len(text):
                m = 0
                while m < 1 and end + m < j:
                    if text[end + m] not in "、。」▼▽":
                        break
                    m += 1
                nt.mess[nt.cur_y] = self.nd.eval_str(text[k:end + m])
                k += m
            else:
                nt.mess[nt.cur_y] = self.nd.eval_str(text[k:])
            nt.color[nt.cur_y] = color
            nt.attr[nt.cur_y] = param_bool1
            nt.cur_y += 1
            i += 1
        return i

    def newpage(self, wait_click):
        """Clear text and start new page."""
        if self.nd is None:
            return
        self.nd.select_state = 1
        if wait_click:
            self.wait(self.nd.autoclick, True)
        if self.ns is not None and self.ns.storage_state == 0:
            self.nd.select.clear()
            self.nd.text.cls()

    def wait(self, ms, click_cancel):
        """Wait for specified milliseconds or click."""
        if not click_cancel:
            # Pure time-based wait
            end_time = time.time() + ms / 1000.0
            while time.time() < end_time:
                if self.ns is not None and self.ns.exit_flag:
                    return
                time.sleep(0.01)
        else:
            if ms == 0:
                # Wait indefinitely for click
                self.nd.click = False
                while True:
                    if self.ns is not None and (self.ns.storage_state != 0 or self.ns.exit_flag):
                        return
                    if self.nd.click:
                        break
                    time.sleep(0.05)
            else:
                remaining = ms
                self.nd.click = False
                while not self.nd.click:
                    if self.ns is not None and (self.ns.storage_state != 0 or self.ns.exit_flag):
                        return
                    if remaining > 100:
                        time.sleep(0.1)
                        remaining -= 100
                    else:
                        time.sleep(remaining / 1000.0)
                        break

    # Menu methods
    def create_menu_save(self, label):
        self.menu_save_label = label

    def create_menu_load(self, label):
        self.menu_load_label = label

    def make_menu(self, savenumber, path, savename_title):
        """Update save/load menu items."""
        pass

    def popup_menu_add(self, s):
        self.menu_items.append(s)

    # Image cache delegate
    def set_image_cache(self, name):
        return NsImageCache.set(name)

    def get_image_width(self, image):
        img = NsImageCache.get(image)
        if img is not None:
            return img.get_width() * 2
        return 0

    def get_image_height(self, image):
        img = NsImageCache.get(image)
        if img is not None:
            return img.get_height() * 2
        return 0

    # Timer delegate
    def timer_exit(self):
        self.timer.exit()

    def timer_clear(self):
        self.timer.clear()

    def timer_read(self):
        return self.timer.read()

    # Archive delegate
    def init_sar(self, filename):
        NsResource.init_sar(filename, self)

    def init_nsa(self, filename):
        NsResource.init_nsa(filename, self)

    # Value storage delegate
    def load_value_storage(self, data, value_num, value_str, start, end):
        NsValueStorage.load_from_bytes(data, value_num, value_str, start, end)

    def save_value_storage(self, value_num, value_str, start, end):
        return NsValueStorage.save_to_bytes(value_num, value_str, start, end)

    def fade_toggle(self):
        if self.nd is None:
            return
        if not self.nd.fade_mode:
            self.nd.fade_mode = True
            self.nd.fade_flag = False
        else:
            self.nd.fade_mode = False
        self.paint_b()

    # see Graphics_.drawImage
    def draw_image(self, surface, source, dest_x, dest_y, flag):
        if dest_x == 0 and dest_y == 0:
            #local_image = pygame.transform.scale(source, (320, 240))
            #surface.blit(local_image, (0, 0))
            if flag == 1:
                local_image = pygame.transform.scale(source, (320, 240))
                surface.blit(local_image, (0, 0))
            else:
                surface.blit(source, (0, 0))
        else:
            #source.get_width(), source.get_height()
            surface.blit(source, (dest_x, dest_y))
