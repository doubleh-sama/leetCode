# LeetCode · C++23

双击上一级的 LeetCode.cmd 打开工程。在 CLion 的 Terminal 中执行下面的命令。

```powershell
.\lc.cmd test 2235
.\lc.cmd new 1
.\lc.cmd test 1
```

- 2235 是已完成的演示，打开 problems/lc2235/solution.hpp 在 return 行打断点，选 lc2235 调试。
- 第 1 题生成两数之和的空实现和三组测试。写好前测试会失败，属于预期。
- 其他题用 new 加题号创建空模板。将力扣的 C++ 类定义贴到 solution.hpp，按题面替换 test.cpp 的占位检查。例如第 217 题可写 `vector<int> a{1, 2, 1}; check(Solution().containsDuplicate(a), "duplicate");`。如未出现目标，请点 Reload CMake Project。
- 每题独立编译，test 命令只运行指定题目。common.hpp 提供本地头文件、ListNode、TreeNode 和 check。设计题可自行替换类名和测试入口。
- 只复制 solution.hpp 全文到力扣网页提交。不会自动登录、上传题目或同步提交记录。
- Windows GCC 与网站评测环境有差异。运行时间、内存、平台预置接口及最终结果以网页为准。
