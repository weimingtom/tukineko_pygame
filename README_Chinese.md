# NScripter Pygame

将 NScripter 视觉小说游戏引擎移植到 Python/Pygame 的实现。

---

## 项目简介

NScripter 是日本成人游戏常用的视觉小说引擎，本项目将其核心逻辑移植为 Python 代码，配合 Pygame 实现游戏运行。主要功能包括：

- 脚本解析与执行（*define / *start 双阶段解析）
- 文本显示与文本窗口
- 背景、精灵、角色立绘渲染
- 按钮与选择分支
- 音效/音乐播放
- 存档与读档
- 全局/局部变量系统
- 特效（震动、淡入淡出等）

---

## 环境依赖

| 依赖 | 说明 |
|------|------|
| Python 3.8+ | 运行时 |
| pygame 2.0+ | 图形渲染与音频 |
| numpy (可选) | surfarray 加速像素操作 |

安装依赖：

```bash
pip install pygame
```

---

## 目录结构

```
py/
├── main.py                     # 程序入口
├── nswindow.py                 # Pygame 窗口与主循环
├── commands/                   # NScripter 命令实现
│   ├── __init__.py
│   ├── base.py                 # 命令基类 (E/F/FE/SE/SF/SFE/VE/VFE)
│   ├── e_commands.py            # E 命令: btn/btnwait/select/wait...
│   ├── f_commands.py            # F 命令: game/intlimit/savenumber
│   ├── fe_commands.py           # FE 命令: add/gosub/goto/if/save...
│   ├── se_commands.py           # SE 命令: setcursor/setwindow...
│   ├── sf_commands.py           # SF 命令: nsa/caption/ld/effect...
│   ├── sfe_commands.py          # SFE 命令: getversion/windoweffect
│   ├── ve_commands.py           # VE 命令: bg/lsp/ld/wave/mp3...
│   └── vfe_commands.py          # VFE 命令: mesbox
├── entry/                      # 游戏数据条目
│   ├── __init__.py
│   ├── nsbutton.py             # 按钮 (NsButton)
│   ├── nscolor.py              # ARGB 颜色 (NsColor)
│   ├── nsdata.py               # 全局游戏状态 (NsData)
│   ├── nseffect.py             # 特效定义 (NsEffect)
│   ├── nsgosub.py              # 子程序返回点 (NsGosub)
│   ├── nsselect.py             # 选择项 (NsSelect)
│   ├── nsshell.py              # 角色立绘 (NsShell)
│   ├── nssprite.py             # 精灵 (NsSprite)
│   └── nstext.py               # 文本缓冲区 (NsText)
├── file/                       # 档案文件读取
│   ├── nsa_entry.py            # NSA 档案条目
│   ├── nsa_file.py             # NSA 档案读取器
│   ├── sar_entry.py            # SAR 档案条目
│   └── sar_file.py            # SAR 档案读取器
├── globals/                   # 全局工具
│   ├── nsthread.py             # NScripter 子线程封装
│   ├── nstimer.py              # 毫秒计时器
│   ├── nsimagecache.py         # LRU 图像缓存 (最多4张)
│   ├── nsimage.py              # 命名图像缓存条目
│   ├── nsresource.py          # 资源加载 (SAR/NSA/文件系统)
│   └── nsvaluestorage.py      # 存档变量序列化
└── parser/                    # 脚本解析器
    ├── __init__.py
    ├── nscripter.py           # NScripter 核心类 (继承 NSParser)
    └── nsparser.py            # 解析器基类
```

---

## 核心模块说明

### 入口与主循环

| 文件 | 类/函数 | 说明 |
|------|---------|------|
| `main.py` | `main()` | 程序入口，创建窗口和数据，运行 Pygame 主循环 |
| `nswindow.py` | `NsWindow` | Pygame 窗口封装，含渲染队列、字体初始化、菜单等 |

### 解析器 (parser/)

NScripter 脚本执行分两个阶段：

1. `*define` 阶段：初始化游戏配置（加载命令）
2. `*start` 阶段：正式执行游戏脚本

| 类 | 说明 |
|----|------|
| `NSParser` | 解析器基类，读取脚本字节流，处理 XOR 解密，调度命令 |
| `NScripter` | 核心执行器，继承 `NSParser`，持有 `NsData`，运行于子线程 |

关键方法：
- `goto_label(label)` — 跳转到指定标签
- `exec()` — 执行一行脚本
- `parse_args()` — 解析命令行参数
- `put_mess(text, is_line_cont)` — 输出文本行

### 命令系统 (commands/)

所有命令继承自 `commands/base.py` 中的基类，共 8 个系列：

| 前缀 | 基类 | 说明 |
|------|------|------|
| `E` | `ECommand` | 执行命令（等待、跳转、选择等） |
| `F` | `FCommand` | 文件/游戏命令 |
| `FE` | `FECommand` | 流程执行（gosub/goto/if 等） |
| `SE` | `SECommand` | 设置执行（光标、窗口等） |
| `SF` | `SFCommand` | 设置流程（资源初始化、效果等） |
| `SFE` | `SFECommand` | 设置流程执行 |
| `VE` | `VECommand` | 可视执行（绘图、播放等） |
| `VFE` | `VFECommand` | 可视流程执行 |

命令通过 `check(line)` 检测行首，`execute()` 执行逻辑。

### 数据条目 (entry/)

| 类 | 说明 |
|----|------|
| `NsData` | 全局状态：变量、标签、颜色、按钮、精灵、历史记录等 |
| `NsText` | 文本缓冲区（行缓冲，每行颜色/属性） |
| `NsColor` | ARGB 颜色，转换 pygame 色元组 |
| `NsButton` | 按钮区域定义 |
| `NsSelect` | 选择项（含标签、行号、高度） |
| `NsSprite` | 精灵（50槽，图像+坐标+透明度+可见性） |
| `NsShell` | 角色立绘（3槽） |
| `NsGosub` | 子程序返回点（8层栈） |
| `NsEffect` | 特效定义 |

### 资源与文件 (file/ + globals/)

| 类 | 说明 |
|----|------|
| `NsResource` | 统一资源加载（优先 SAR > NSA > 文件系统） |
| `SarFile` | SAR 档案读取 |
| `NsaFile` | NSA 档案读取 |
| `NsValueStorage` | 存档变量序列化/反序列化 |
| `NsImageCache` | LRU 图像缓存（容量4，线程安全） |
| `NsTimer` | 子线程计时器（毫秒级） |

---

## 主要类接口

### NsWindow

```python
class NsWindow:
    SCREEN_W, SCREEN_H = 640, 480      # 窗口尺寸
    INTERNAL_W, INTERNAL_H = 1280, 960  # 内部渲染尺寸

    def init(self, nd: NsData, path: str) -> None:
        """初始化窗口、游戏数据、游戏路径"""

    def request_render(self, mode: str) -> None:
        """从子线程请求渲染（mode: 'b' 后景 或 'f' 前景）"""

    def process_render_request(self) -> None:
        """主循环调用，处理渲染队列"""

    def paint_b(self) -> None:
        """绘制后景（背景/文字窗口/精灵）"""

    def paint_f(self) -> None:
        """绘制前景（按钮等覆盖层）"""

    def newpage(self, wait_click: bool) -> None:
        """新文本页面"""

    def wait(self, ms: int, click_cancel: bool) -> None:
        """等待一段时间，可选点击取消"""

    def put_mess(self, nt, mess, color, param_bool1, line_cont) -> None:
        """输出一行文本到文本窗口"""
```

### NsData

```python
class NsData:
    value_num: list[int]    # 数值变量 [0..4095]
    value_str: list[str]    # 字符串变量 [0..4095]
    text: NsText            # 文本缓冲区
    text_color: NsColor     # 当前文本颜色
    gosub: list[NsGosub]    # 子程序栈 (8层)
    label: dict             # 标签表
    sprite: list[NsSprite]  # 精灵列表 (50槽)
    shell: list[NsShell]    # 角色立绘 (3槽)
    btn: list[NsButton]     # 按钮列表
    select: list[NsSelect]  # 选择项列表
    # ...

    def eval_num(self, s: str) -> int:
        """求值: 直接数 / %变量 / 别名"""

    def eval_str(self, s: str) -> str:
        """字符串求值: $变量 / 别名 / 常量"""

    def eval_color(self, s: str) -> NsColor:
        """解析 #RRGGBB 颜色字符串"""

    def eval_boolean(self, s: str) -> bool:
        """布尔求值"""
```

### NsValueStorage

```python
class NsValueStorage:
    @staticmethod
    def save_to_bytes(value_num, value_str, param1, param2) -> bytes:
        """将变量区间 [param1, param2] 序列化为字节"""

    @staticmethod
    def load_from_bytes(data, value_num, value_str, param1, param2) -> None:
        """从字节反序列化到变量区间"""

    @staticmethod
    def save(stream, value_num, value_str, param1, param2) -> None:
        """保存到文件流"""

    @staticmethod
    def load(stream, value_num, value_str, param1, param2) -> None:
        """从文件流加载"""
```

### NsImageCache

```python
class NsImageCache:
    MAX_CACHE = 4  # 最大缓存数

    @classmethod
    def init(cls, screen) -> None:
        """初始化（主线程调用）"""

    @classmethod
    def get(cls, name: str) -> pygame.Surface:
        """获取图像，不在缓存则加载"""

    @classmethod
    def set(cls, name: str) -> bool:
        """设置图像到缓存"""

    @classmethod
    def process_pending(cls) -> None:
        """处理子线程挂起的图像加载（主线程调用）"""
```

---

## 快速上手

### 启动游戏

```bash
cd py
python main.py [游戏数据目录]
```

默认路径为 `./`，需包含：

- `NSCRIPT.DAT` — 游戏脚本（必需）
- `GLOVAL.SAV` — 全局存档（可选）
- `*.SAR` 或 `*.NSA` — 资源包（可选）
- 图片/音频文件（可选）

### 运行结构

```
main.py (主线程)
  └─ NsWindow (pygame 窗口)
         └─ Pygame 主循环
              └─ process_render_request()  处理渲染队列
              └─ pygame 事件处理 (点击/键盘)

  └─ NsThread (子线程)
         └─ NScripter.run()
              └─ 命令调度 → paint_b() / paint_f()
                   └─ request_render() 放入队列
```

---

## 存档变量

- `value_num[0..199]` — 局部变量（不跨存档）
- `value_num[200..4095]` — 全局变量（写入 GLOVAL.SAV）
- `value_str[0..4095]` — 字符串变量（同样分区）

---

## 已知限制

- AVI 视频播放命令 `avi` 未实现
- 部分 `setwindow` 阴影/下划线样式未完整实现
- `nscript.DAT` 的 label 跳转逻辑待完善
- 未实现 CD 音轨 (cdfadeout) 相关功能

---

*生成时间：2026-05-10*
