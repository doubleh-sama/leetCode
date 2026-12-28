#include "../../cases.hpp"
#include "solution.hpp"

int main() {
    lc::Suite suite;
    auto run = [&](string name, int x, int y, int expected) {
        suite.test(name, to_string(x) + ", " + to_string(y), expected,
                   [&] { return Solution().sum(x, y); });
    };
    run("positive", 8, 11, 19);
    run("opposite", -7, 7, 0);
    run("negative", -2, -9, -11);
    return suite.finish();
}
