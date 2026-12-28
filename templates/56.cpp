#include "../../cases.hpp"
#include "solution.hpp"

int main() {
    using Intervals = vector<vector<int>>;
    lc::Suite suite;
    auto run = [&](Intervals ranges, Intervals expected) {
        suite.test("intervals", lc::show(ranges), expected,
                   [&] { return Solution().merge(ranges); },
                   [](Intervals v) { sort(v.begin(), v.end()); return v; });
    };
    run({{1, 3}, {2, 6}, {8, 10}}, {{1, 6}, {8, 10}});
    run({{4, 5}, {1, 4}}, {{1, 5}});
    run({{1, 8}, {3, 4}, {1, 8}}, {{1, 8}});
    return suite.finish();
}
