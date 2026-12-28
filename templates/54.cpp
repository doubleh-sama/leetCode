#include "../../cases.hpp"
#include "solution.hpp"

int main() {
    lc::Suite suite;
    auto run = [&](vector<vector<int>> matrix, vector<int> expected) {
        suite.test("spiral", lc::show(matrix), expected,
                   [&] { return Solution().spiralOrder(matrix); });
    };
    run({{1, 2, 3}, {4, 5, 6}}, {1, 2, 3, 6, 5, 4});
    run({{7}}, {7});
    run({{8}, {9}}, {8, 9});
    run({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, {1, 2, 3, 6, 9, 8, 7, 4, 5});
    return suite.finish();
}
