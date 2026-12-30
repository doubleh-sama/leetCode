# LeetCode · C++23

## 在新目录开始

需要 Python 3.10+、支持 C++23 的 GCC 或 Clang、CMake 3.20+ 和 Ninja。Windows 可以直接使用 CLion 附带的 MinGW 和构建工具。在仓库根目录运行以下命令。

```bash
# Windows Git Bash
bash setup.sh
./lc.cmd test 2235
./lc.cmd strict 2235
```

PowerShell 用 `.\lc.cmd setup`、`.\lc.cmd test 2235`、`.\lc.cmd strict 2235`。Linux 上可用 `python3 lc.py setup` 和 `python3 lc.py strict 2235`，需要自行安装工具链。用 `new` 可以只生成文件，不启动 IDE。

- `doctor` 列出工具和手册位置。Windows 优先找 `py -3`，其次是 PATH 里的 `python.exe`。CLion 安装位置特殊时，把 `CLION_HOME` 指向含 `bin` 的安装目录。也可通过 PATH 提供工具，`CXX` 可指定单个编译器程序。
- `setup` 检查依赖并生成 Strict 构建目录，不安装软件。只迁移源码，不拷贝 `build`、`cmake-build-*` 或 `.idea`。更换编译器时也建议使用新的构建目录。
- 平时用 `test` 快速编译单题。`strict` 用 CMake + Ninja 构建选定目标，用 CTest 只运行这一题，测试限时 5 秒。增量构建不会重复打印未重新编译文件的警告。

### 三套构建预设

| 预设 | 用途 |
| --- | --- |
| `debug` | 常规调试 |
| `release` | 优化构建 |
| `strict` | Debug 额外开启 `-Wshadow -Wconversion -Wsign-conversion -Wformat=2`，使用 libstdc++ 时启用 `_GLIBCXX_ASSERTIONS` |

三套构建分别位于 `build/presets/` 下。Strict 的警告不阻断运行，测试通过后还要看警告。在工具链已加入 PATH 的终端里，也可直接运行下面的命令。

```bash
cmake --preset strict
cmake --build --preset strict --target lc2235
ctest --preset strict -R '^lc2235$'
```

### 手册和进度

`./lc.cmd plan` 打开[十二周手册](./docs/practice.html)。进度在浏览器里，不在 Git 里。如果本机已有旧手册，可用 `.local/plan.txt` 指向它的完整 HTML 路径。旧文件找不到时回到随仓库提供的页面。

换目录、换浏览器或换电脑前，用原浏览器在原手册点「备份 JSON」。新页面点「导入 JSON」，确认前备份当前记录。JSON 包括周次、用时、结果和备注，不包含计时器。请保存在仓库外。Markdown 只供阅读。

## 每天一小时

| 时间 | 做什么 | 留下什么 |
| --- | --- | --- |
| 5 分钟 | 读题，确认输入范围和返回值 | 一个能推翻直觉的边界用例 |
| 30 分钟 | 独立写 `solution.hpp`，卡住时先要提示或反例 | 在手册记下从读题到想清方法的用时 |
| 15 分钟 | 用 `test.cpp` 验证，必要时打断点，再复制解法到力扣网页自行提交 | 记录首次通过的总用时和是否用过提示，未通过就留空 |
| 10 分钟 | 解释关键步骤为什么成立，整理反例和复杂度 | 一篇能用来闭卷重写的题目复盘 |

## 每题收尾

在对话里说「第 49 题做完了」即可开始复盘。若已在力扣通过，可以直接说「第 49 题 AC 了」。本地测试结果和网页判题结果分别记录。

每题的 `solution.hpp`、`test.cpp` 和 `README.md` 放在同一目录。复盘后一起提交到 GitHub，并更新下方索引。也可以先按 `Alt + F12` 在终端自行提交代码，再补复盘。重做时在原笔记里追加经验，保留第一次的判断和错误。

## 复盘索引

| 题目 | 重写前先想一想 |
| --- | --- |
| [0001 · 两数之和](./problems/lc0001/README.md) | 遍历到当前下标时，哈希表里应该保存哪些信息？为什么先查再存？ |

## CLion 快捷键

| 快捷键 | CLion 工具 → LeetCode | 用途 |
|---|---|---|
| Ctrl + Alt + 1 | LC1 Open | 输入题号。已有题目直接打开，不覆盖。|
| Ctrl + Alt + 2 | LC2 Test | 根据当前 solution.hpp 或 test.cpp 识别题号，只编译这题，限时 5 秒。|
| Ctrl + Alt + 3 | LC3 Switch | 打开同一题的测试或解法。|
| Ctrl + Alt + 4 | LC4 Copy | 复制当前题的 solution.hpp 全文，自己到网页提交。|
| Ctrl + Alt + 5 | LC5 Focus | 把调试目标 lc_focus 指向当前题，不执行代码。|
| Ctrl + Alt + 6 | LC6 Plan | 打开原来的本地练习手册，计时、选题和复盘。|
| Ctrl + Alt + 7 | LC7 Strict | 对当前题做严格编译检查和单题测试。|

打开题目或执行单题测试也会同步 lc_focus。单纯切换已打开的标签不会改变调试题号。手动换题后先按 Ctrl + Alt + 5，确认顶部选择 Debug 和 lc_focus，再按 Shift + F9 调试，Shift + F10 运行。也能按 Alt + Shift + F9 直接选单题目标。

第 1、49、56、3、54 题有空函数和测试。第 2235 题是已完成的演示。其他题先粘贴力扣的 C++ 类定义，再在 test.cpp 中填样例。空实现测试失败是预期行为。测试里的微秒数据仅供参考，和网页判题耗时不可直接比较。

用 `Ctrl + Alt + L` 格式化当前文件，`Ctrl + Shift + F12` 收起或恢复工具窗口。快捷键基于 Windows 默认方案，工具会核对当前工程，避免在其他项目误运行。

在新的 Windows 电脑或路径上，`.\lc.cmd setup` 会用当前 Python 和工程路径生成 `build/clion/tools/LeetCode.xml`、`build/clion/keymaps/LeetCode Windows.xml`。退出 CLion 后，将这两个文件分别放入对应版本 `%APPDATA%\JetBrains\CLion<版本>\tools` 与 `keymaps` 目录。若有同名自定义文件，请先备份并合并差异。重开 CLion，在「设置 → 键位映射」选择 `LeetCode Windows`。不要直接导入仓库里含占位符的模板。移动工程或更换 Python 路径后重新生成和导入。

CLion 还可在 CMake 设置中使用 `Ninja Strict` 预设，或新建名为 `Strict` 的 Debug 配置，CMake 选项填 `-DDEV_STRICT=ON`，构建目录选 `cmake-build-strict`。这与单题快捷操作可以独立使用。

## 终端备用命令

```powershell
.\lc.cmd open 49
.\lc.cmd test 49
.\lc.cmd focus 49
.\lc.cmd copy 49
```

力扣网页只提交 `solution.hpp` 的内容。common.hpp 提供本地常用头文件、ListNode 与 TreeNode，cases.hpp 负责跑样例。新增题目后如果单题目标尚未显示，可用 Reload CMake Project。全量 CTest 会包含未完成的题目。默认用 Debug，性能检查可选择 Release。
