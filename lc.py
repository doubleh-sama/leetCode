"""Windows / CLion helper. No LeetCode credentials or submission access."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parent
IDE = Path(os.environ.get("IDE_HOME", str(Path.home() / "AppData/Local/Programs/CLion")))
MINGW = IDE / "bin/mingw/bin"
SIGNATURES = {
    1: "vector<int> twoSum(vector<int>& nums, int target)",
    3: "int lengthOfLongestSubstring(string s)",
    49: "vector<vector<string>> groupAnagrams(vector<string>& strs)",
    54: "vector<int> spiralOrder(vector<vector<int>>& matrix)",
    56: "vector<vector<int>> merge(vector<vector<int>>& intervals)",
    2235: "int sum(int num1, int num2)",
}
EMPTY = """class Solution {
public:
    // Paste the method signature from LeetCode and implement it here.
};
"""
DRIVER = """#include "../../cases.hpp"
#include "solution.hpp"

int main() {
    lc::Suite suite;
    // Example: suite.test("sample", "2, 3", 5, [] { return Solution().sum(2, 3); });
    // Add your examples here. An empty test suite deliberately fails.
    return suite.finish();
}
"""


def locate(value):
    if re.fullmatch(r"(?:lc)?[0-9]{1,6}", value, re.I):
        number = int(re.sub("^lc", "", value, flags=re.I))
    else:
        path = Path(value).resolve()
        if path.name not in ("solution.hpp", "test.cpp") or path.parent.parent != ROOT / "problems":
            raise ValueError("Select problems/lcNNNN/solution.hpp or test.cpp first.")
        if not re.fullmatch(r"lc[0-9]{4,6}", path.parent.name):
            raise ValueError("Unexpected problem folder.")
        number = int(path.parent.name[2:])
    if not 1 <= number <= 999999:
        raise ValueError("Use a positive problem number, for example 49.")
    folder = ROOT / "problems" / f"lc{number:04d}"
    if folder.resolve() != folder:
        raise ValueError("Unexpected problem path.")
    return number, folder


def create(number, folder):
    if folder.exists():
        raise ValueError("Folder exists. Nothing overwritten. Use open instead.")
    solution = EMPTY
    if number in SIGNATURES:
        solution = ("class Solution {\npublic:\n    " + SIGNATURES[number]
                    + " {\n        // TODO\n        return {};\n    }\n};\n")
    source = ROOT / "templates" / f"{number}.cpp"
    driver = source.read_text(encoding="utf-8") if source.exists() else DRIVER
    folder.mkdir()
    for name, body in (("solution.hpp", solution), ("test.cpp", driver)):
        with (folder / name).open("x", encoding="utf-8", newline="\n") as f:
            f.write(body)
    # Notify the project's CMake file watcher when a target is added.
    (ROOT / "CMakeLists.txt").touch(exist_ok=True)
    print("Created", folder)


def select(folder):
    active = ROOT / "build/active.cpp"
    active.parent.mkdir(exist_ok=True)
    body = f'#include "../problems/{folder.name}/test.cpp"\n'
    if not active.exists() or active.read_text(encoding="utf-8") != body:
        tmp = active.with_suffix(".next")
        tmp.write_text(body, encoding="utf-8", newline="\n")
        tmp.replace(active)
    print(f"lc_focus -> {folder.name}", flush=True)


def run_test(folder):
    build = ROOT / "build/local"
    build.mkdir(parents=True, exist_ok=True)
    exe = build / (folder.name + ".exe")
    env = os.environ.copy()
    env["PATH"] = str(MINGW) + os.pathsep + env.get("PATH", "")
    start = perf_counter()
    subprocess.run([str(MINGW / "g++.exe"), "-std=c++23", "-O0", "-g", "-Wall", "-Wextra",
                    "-Wpedantic", str(folder / "test.cpp"), "-o", str(exe)],
                   check=True, env=env)
    print(f"{folder.name} | compiled in {perf_counter()-start:.2f}s | timeout 5s", flush=True)
    return subprocess.run([str(exe)], cwd=folder, timeout=5, env=env).returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["new", "open", "test", "pair", "copy", "focus", "plan"])
    parser.add_argument("problem", nargs="?")
    parser.add_argument("--project")
    args = parser.parse_args()
    if args.project is not None and Path(args.project).resolve() != ROOT:
        parser.error("Use these actions only in the LeetCode project.")
    if args.action == "plan":
        if not args.problem or not Path(args.problem).is_file():
            parser.error("Local practice planner not found.")
        os.startfile(str(Path(args.problem).resolve()))
        return 0
    number, folder = locate(args.problem or "")
    if args.action == "new" or (args.action == "open" and not folder.exists()):
        create(number, folder)
    solution, driver = folder / "solution.hpp", folder / "test.cpp"
    if not all(p.is_file() and p.resolve() == p for p in [solution, driver]):
        parser.error("Missing solution.hpp or test.cpp. Use new or restore missing files.")
    if args.action == "copy":
        code = solution.read_text(encoding="utf-8-sig")
        subprocess.run([str(Path(os.environ["SystemRoot"]) / "System32/clip.exe")],
                       input=code.encode("utf-16-le"), check=True)
        print("Copied solution.hpp only. No submission was made.")
        return 0
    select(folder)
    if args.action == "test":
        return run_test(folder)
    if args.action in ("open", "pair"):
        path = driver if args.action == "pair" and Path(args.problem).name == "solution.hpp" else solution
        subprocess.Popen([str(IDE / "bin/clion64.exe"), "--line", "1", str(path)],
                         cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
