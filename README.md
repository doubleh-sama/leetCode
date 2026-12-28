# LeetCode · C++23

## 每天一小时

| 快捷键 | CLion 工具 → LeetCode | 用途 |
|---|---|---|
| Ctrl + Alt + 1 | LC1 Open | 输入题号。已有题目直接打开，不覆盖。|
| Ctrl + Alt + 2 | LC2 Test | 根据当前 solution.hpp 或 test.cpp 识别题号，只编译这题，限时 5 秒。|
| Ctrl + Alt + 3 | LC3 Switch | 打开同一题的测试或解法。|
| Ctrl + Alt + 4 | LC4 Copy | 复制当前题的 solution.hpp 全文，自己到网页提交。|
| Ctrl + Alt + 5 | LC5 Focus | 把调试目标 lc_focus 指向当前题，不执行代码。|
| Ctrl + Alt + 6 | LC6 Plan | 打开原来的本地练习手册，计时、选题和复盘。|

打开题目或执行单题测试也会同步 lc_focus。单纯切换已打开的标签不会改变调试题号。手动换题后先按 Ctrl + Alt + 5，确认顶部选择 Debug 和 lc_focus，再按 Shift + F9 调试，Shift + F10 运行。也能按 Alt + Shift + F9 直接选单题目标。

第 1、49、56、3、54 题有空函数和测试。第 2235 题是已完成的演示。其他题先粘贴力扣的 C++ 类定义，再在 test.cpp 中填样例。空实现测试失败是预期行为。测试里的微秒数据仅供参考，和网页判题耗时不可直接比较。

用 Ctrl + Alt + L 格式化当前文件，Ctrl + Shift + F12 收起或恢复工具窗口。IDE 选用 JetBrains Mono 16、微软雅黑后备和 One Dark Vivid。快捷键配置基于 Windows 默认方案，工具只在本机此工程中工作。其他项目建议切回默认键位方案。

## 终端备用命令

```powershell
.\lc.cmd open 49
.\lc.cmd test 49
.\lc.cmd focus 49
.\lc.cmd copy 49
```

只提交 solution.hpp。common.hpp 提供本地常用头文件、ListNode 与 TreeNode，cases.hpp 负责跑样例。新增题目后如果单题目标尚未显示，可用 Reload CMake Project。全量 CTest 会包含未完成的题目。默认用 Debug，性能检查可选择 Release。
