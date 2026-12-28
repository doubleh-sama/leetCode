#include "../../cases.hpp"
#include "solution.hpp"

int main() {
    lc::Suite suite;
    auto run = [&](string text, int expected) {
        suite.test("length", lc::show(text), expected,
                   [&] { return Solution().lengthOfLongestSubstring(text); });
    };
    run("abcabcbb", 3);
    run("", 0);
    run("abba", 2);
    run("  ", 1);
    return suite.finish();
}
