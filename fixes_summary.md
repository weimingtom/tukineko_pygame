# NScripter Pygame 运行时错误修复总结

## 修复概览

本次修复了 py 目录下 pygame 代码的多个运行时错误，涉及线程安全、整数转换、导入命名、缩进错误、文件 IO 等多个方面。

---

## 修复详情

### 1. `nscripter.py` - 导入名称错误

**问题**：`EPrintCommand`、`EQuakeCommand`、`VEPrintCommand`、`VEQuakeCommand` 在命令文件中实际类名为 `PrintCommand` 和 `QuakeCommand`，导致运行时 `ImportError`。

**修复**：在导入时使用别名重定向：
```python
from commands.e_commands import (
    ..., PrintCommand as EPrintCommand,
    QuakeCommand as EQuakeCommand, ...
)
from commands.ve_commands import (
    ..., PrintCommand as VEPrintCommand,
    QuakeCommand as VEQuakeCommand, ...
)
```

---

### 2. `nscripter.py` - `_load_log_data` 缩进错误

**问题**：`name_bytes = bytearray()` 及后续行被多缩进了一层，导致 `IndentationError`。

**修复**：修正缩进层级。

---

### 3. `nsvaluestorage.py` - 有符号整数转换丢失

**问题**：`load_from_bytes` 将 32-bit 有符号整数（如 -1）读取为无符号值（4294967295），Java 的 int 类型是有符号的。

**修复**：
- `load_from_bytes`：添加有符号转换
```python
raw = data[pos] | (data[pos+1]<<8) | (data[pos+2]<<16) | (data[pos+3]<<24)
value_num[i] = raw - 0x100000000 if raw >= 0x80000000 else raw
```
- `save_to_bytes`：负数转无符号存储
```python
if v < 0:
    v = v + 0x100000000
```

---

### 4. `nscripter.py` - `_load_global_data` 变量未定义

**问题**：如果 `GLOVAL.SAV` 不存在，`data` 未赋值就传入 `load_from_bytes`。

**修复**：添加 `data = None` 初始化和 `if data is not None` 检查。

---

### 5. `nscripter.py` - `save_local_data` 缺少 `import io`

**问题**：方法中使用了 `io.BytesIO` 但文件头未导入。

**修复**：在 nscripter.py 顶部添加 `import io`。

---

### 6. `nscripter.py` - `NSCRIPT.DAT` 文件不存在时无提示

**问题**：游戏脚本文件不存在时直接崩溃，无友好错误信息。

**修复**：添加存在性检查和错误退出逻辑。

---

### 7. `nscripter.py` - `_load_log_data` XOR 解密越界字节

**问题**：`b - 256` 对超出 byte 范围的值产生负数，导致 `bytearray.append` 报错。

**修复**：改用 `b & 0xFF` 确保值在有效范围内。

---

### 8. `nstext.py` - 共享引用问题

**问题**：`[NsColor.white] * height` 创建的是同一个对象引用，修改一处会影响所有行。

**修复**：改用列表推导式：
```python
self.color = [NsColor.white for _ in range(height)]
```

---

### 9. `nswindow.py` + `nscripter.py` - pygame 线程安全问题

**问题**：子线程中调用 `paint_b()`/`paint_f()` 等操作 pygame surface，pygame 不是线程安全的。

**修复**：引入渲染请求队列 `render_queue`，子线程将绘制指令放入队列，主循环从队列取出执行。

---

### 10. `nswindow.py` - `wait()` 中调用 `_process_events()`

**问题**：从子线程调用 pygame 事件处理不安全。

**修复**：`wait()` 中不再调用 `_process_events()`，仅处理 `RENDER_REQUEST` 类型事件，其余事件由主循环处理。

---

### 11. `nsresource.py` - `convert_alpha` 异常未处理

**问题**：在没有初始化 pygame display 的环境下调用 `convert_alpha()` 会抛异常导致崩溃。

**修复**：添加 try/catch fallback，使用 `convert()` 替代。

---

### 12. `nsdata.py` - `eval_num` 负数索引越界

**问题**：负数索引访问 `value_num` 时 Python 不会像 Java 那样自动越界处理。

**修复**：添加 0 <= idx < len 检查和警告输出。

---

### 13. `nsparser.py` - `$` 变量替换后循环索引未前进

**问题**：变量替换后 `i` 未前进，可能导致死循环。

**修复**：替换后 `i += len(var_val)`。

---

### 14. `nscripter.py` - `_text_w`/`_text_sharp` 缺少参数保护

**问题**：`!w` 或 `#` 后无参数时 `int()` 抛 `ValueError`。

**修复**：添加长度检查和 try/catch。

---

### 15. `nsvaluestorage.py` - `load` 方法实现错误

**问题**：`load` 方法内部逻辑混乱，无法正确加载数据。

**修复**：改为调用 `load_from_bytes` 实现。

---

## 文件修改列表

| 文件路径 | 修改内容 |
|---|---|
| `parser/nscripter.py` | 导入别名、缩进、变量定义、io 导入、文件检查、XOR 解密、wait 参数 |
| `parser/nsparser.py` | $ 变量替换后索引前进 |
| `globals/nsvaluestorage.py` | 有符号整数转换、load 方法重写 |
| `globals/nsresource.py` | convert_alpha 异常处理 |
| `globals/nsimagecache.py` | 线程安全图片加载队列 |
| `entry/nstext.py` | 列表推导替代重复引用 |
| `entry/nsdata.py` | eval_num 索引越界检查 |
| `nswindow.py` | 渲染队列、主循环处理 |
| `main.py` | 主循环处理渲染请求 |

---

*生成时间：2026-05-10*
