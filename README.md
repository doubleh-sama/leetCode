# LeetCode · C++23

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

力扣网页只提交 `solution.hpp` 的内容。common.hpp 提供本地常用头文件、ListNode 与 TreeNode，cases.hpp 负责跑样例。新增题目后如果单题目标尚未显示，可用 Reload CMake Project。全量 CTest 会包含未完成的题目。默认用 Debug，性能检查可选择 Release。
