"""Local C++ exercises. Never contacts the judge."""
import argparse
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
prefix = '#include "../../common.hpp"\n#include "solution.hpp"\n\n'
generic = """class Solution {
public:
    // Paste the C++ method signature from the problem, then implement it.
};
"""
driver = """int main() {
    // Replace this line with e.g. check(Solution().method(args) == expected, "example 1");
    check(false, "TODO: add test cases in test.cpp");
}
"""
two_sum = """class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        // TODO
        return {};
    }
};
"""
two_tests = """int main() {
    auto run = [](vector<int> nums, int target) {
        const auto original = nums;
        auto ans = Solution().twoSum(nums, target);
        auto valid = [&](int i) { return i >= 0 && i < static_cast<int>(original.size()); };
        return ans.size() == 2 && valid(ans[0]) && valid(ans[1]) && ans[0] != ans[1] &&
               static_cast<long long>(original[ans[0]]) + original[ans[1]] == target;
    };
    check(run({2, 7, 11, 15}, 9), "sample");
    check(run({3, 3}, 6), "duplicates");
    check(run({8, -1, 2, -5}, -6), "negative");
}
"""


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=["new", "test"])
    cli.add_argument("number", type=int)
    args = cli.parse_args()
    if not 1 <= args.number <= 999999:
        cli.error("Expected a positive LeetCode number.")
    target = f"lc{args.number:04d}"
    folder = root / "problems" / target
    if args.action == "new":
        if folder.exists():
            cli.error(f"{target} already exists. No files changed.")
        folder.mkdir()
        solution, tests = (two_sum, two_tests) if args.number == 1 else (generic, driver)
        (folder / "solution.hpp").write_text(solution, encoding="utf-8")
        (folder / "test.cpp").write_text(prefix + tests, encoding="utf-8")
        print("Created", folder)
        print("Edit solution.hpp and test.cpp. Reload CMake in CLion.")
        return 0
    if not folder.is_dir():
        cli.error(f"Run lc.cmd new {args.number} first.")
    build = root / "build" / "local"
    build.mkdir(parents=True, exist_ok=True)
    exe = build / (target + ".exe")
    subprocess.run(["g++", "-std=c++23", "-O0", "-g", "-Wall", "-Wextra", "-Wpedantic",
                    str(folder / "test.cpp"), "-o", str(exe)], check=True)
    return subprocess.run([str(exe)], cwd=folder, timeout=5).returncode


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
