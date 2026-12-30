"""Practice locally. No LeetCode credentials or submission access."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import webbrowser
import xml.etree.ElementTree as ET
from time import perf_counter

ROOT = Path(__file__).resolve().parent
WINDOWS = os.name == "nt"
PLANNER = ROOT / "docs/practice.html"
IDE_TOOLS = ("bin/mingw/bin", "plugins/cmake/bin/cmake/win/x64/bin", "bin/ninja/win/x64")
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


def clion_home():
    """A CLion install is optional for command-line builds."""
    for key in ("CLION_HOME", "IDE_HOME"):
        if os.environ.get(key):
            return Path(os.environ[key]).expanduser().resolve()
    if WINDOWS:
        local = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData/Local"))
        jb = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "JetBrains"
        candidates = [local / "Programs/CLion", *sorted(jb.glob("CLion*"), reverse=True)]
        for path in candidates:
            if (path / "bin/clion64.exe").is_file():
                return path
    exe = shutil.which("clion64.exe" if WINDOWS else "clion")
    return Path(exe).resolve().parent.parent if exe else None


def tool_env():
    env = os.environ.copy()
    home = clion_home()
    dirs = []
    if WINDOWS and home:
        dirs = [str(home / p) for p in IDE_TOOLS if (home / p).is_dir()]
    # The executable's directory also supplies the matching MinGW runtime.
    if env.get("CXX"):
        path = shutil.which(env["CXX"])
        if not path:
            raise ValueError("CXX must name one available compiler executable without flags.")
        dirs.insert(0, str(Path(path).resolve().parent))
    env["PATH"] = os.pathsep.join([*dirs, env.get("PATH", "")])
    return env


def executable(name, env):
    path = shutil.which(name, path=env["PATH"])
    if not path:
        raise ValueError(f"Missing {name}. Set CLION_HOME or add the tool to PATH.")
    return str(Path(path).resolve())


def compiler(env):
    if env.get("CXX"):
        return executable(env["CXX"], env)
    for name in ("g++", "clang++", "c++"):
        if shutil.which(name, path=env["PATH"]):
            return executable(name, env)
    raise ValueError("Missing C++ compiler. Set CLION_HOME or add GCC / Clang to PATH.")


def run_test(folder):
    build = ROOT / "build/local"
    build.mkdir(parents=True, exist_ok=True)
    exe = build / (folder.name + (".exe" if WINDOWS else ""))
    env = tool_env()
    start = perf_counter()
    subprocess.run([compiler(env), "-std=c++23", "-O0", "-g", "-Wall", "-Wextra",
                    "-Wpedantic", str(folder / "test.cpp"), "-o", str(exe)],
                   check=True, env=env)
    print(f"{folder.name} | compiled in {perf_counter()-start:.2f}s | timeout 5s", flush=True)
    return subprocess.run([str(exe)], cwd=folder, timeout=5, env=env).returncode


def configure_strict():
    env = tool_env()
    compiler(env)
    cmake = executable("cmake", env)
    executable("ninja", env)
    executable("ctest", env)
    subprocess.run([cmake, "--preset", "strict"], cwd=ROOT, env=env, check=True)
    return env


def strict(folder):
    env = configure_strict()
    subprocess.run([executable("cmake", env), "--build", "--preset", "strict",
                    "--target", folder.name], cwd=ROOT, env=env, check=True)
    return subprocess.run([executable("ctest", env), "--preset", "strict",
                           "-R", f"^{folder.name}$", "-V"], cwd=ROOT, env=env).returncode


def export_clion():
    # Generate machine-local paths, never commit them or run a script from
    # whichever unrelated project happens to have keyboard focus.
    output = ROOT / "build/clion"
    tools = ET.parse(ROOT / "tools/LeetCode.xml")
    for opt in tools.iter("option"):
        if opt.get("name") == "COMMAND":
            opt.set("value", sys.executable)
        elif opt.get("name") == "PARAMETERS":
            opt.set("value", opt.get("value").replace("@SCRIPT@", str(ROOT / "lc.py")))
        elif opt.get("name") == "WORKING_DIRECTORY":
            opt.set("value", ROOT.as_posix())
    for part in ("tools", "keymaps"):
        (output / part).mkdir(parents=True, exist_ok=True)
    tools.write(output / "tools/LeetCode.xml", encoding="utf-8")
    shutil.copyfile(ROOT / "tools/LeetCode Windows.xml", output / "keymaps/LeetCode Windows.xml")
    print(f"CLion files for this checkout: {output}. See README.md to import.")


def planner_path(old_path):
    # The previous browser file URL may still hold the user's progress.
    override = ROOT / ".local/plan.txt"
    if override.is_file():
        old_path = override.read_text(encoding="utf-8-sig").strip()
    if old_path:
        page = Path(old_path)
        if page.suffix.lower() == ".html" and page.is_file():
            return page.resolve()
        print("Previous planner not found. Using the bundled page.", file=sys.stderr)
    if not PLANNER.is_file():
        raise ValueError("Missing docs/practice.html")
    return PLANNER


def launch_editor(path):
    home = clion_home()
    if WINDOWS:
        editor = home / "bin/clion64.exe" if home else None
    else:
        editor = shutil.which("clion")
    if not editor or not Path(editor).is_file():
        raise ValueError(f"CLion not found. Open {path} manually or set CLION_HOME on Windows.")
    subprocess.Popen([str(editor), "--line", "1", str(path)], cwd=ROOT,
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["new", "open", "test", "strict", "pair", "copy",
                                           "focus", "plan", "setup", "doctor"])
    parser.add_argument("problem", nargs="?")
    parser.add_argument("--project")
    args = parser.parse_args()
    if args.project is not None and Path(args.project).resolve() != ROOT:
        parser.error("Use these actions only in the LeetCode project.")
    if args.action in ("setup", "doctor"):
        env = tool_env()
        print(f"Root: {ROOT}\nPython: {sys.executable}\nCompiler: {compiler(env)}")
        for tool in ("cmake", "ctest", "ninja"):
            print(f"{tool}: {executable(tool, env)}")
        print("Planner:", planner_path(None))
        print("CLion:", clion_home() or "not detected (optional)", flush=True)
        if args.action == "setup":
            configure_strict()
            if WINDOWS:
                export_clion()
        return 0
    if args.action == "plan":
        page = planner_path(args.problem)
        if WINDOWS:
            os.startfile(str(page))
        elif not webbrowser.open(page.as_uri()):
            raise ValueError(f"Open {page} manually.")
        return 0
    number, folder = locate(args.problem or "")
    if args.action == "new" or (args.action == "open" and not folder.exists()):
        create(number, folder)
    solution, driver = folder / "solution.hpp", folder / "test.cpp"
    if not all(p.is_file() and p.resolve() == p for p in [solution, driver]):
        parser.error("Missing solution.hpp or test.cpp. Use new or restore missing files.")
    if args.action == "copy":
        if not WINDOWS:
            raise ValueError(f"Open {solution} and copy its contents.")
        code = solution.read_text(encoding="utf-8-sig")
        subprocess.run([str(Path(os.environ["SystemRoot"]) / "System32/clip.exe")],
                       input=code.encode("utf-16-le"), check=True)
        print("Copied solution.hpp only. No submission was made.")
        return 0
    select(folder)
    if args.action == "test":
        return run_test(folder)
    if args.action == "strict":
        return strict(folder)
    if args.action in ("open", "pair"):
        path = driver if args.action == "pair" and Path(args.problem).name == "solution.hpp" else solution
        launch_editor(path)
    return 0


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10+ required")
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as exc:
        sys.exit(exc.returncode)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
