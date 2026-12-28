
#include "../../cases.hpp"
#include "solution.hpp"

int main() {
    lc::Suite suite;
    using Indices = vector<int>;
    auto canonical = [](Indices v) {
        std::sort(v.begin(), v.end());
        return v;
    };
    auto run = [&](const string& name, vector<int> nums,
                   int target, const Indices& expected) {
        auto input = lc::show(nums) + ", target=" + to_string(target);
        auto solve = [&] { return Solution().twoSum(nums, target); };
        suite.test(name, input, expected, solve, canonical);
    };
    run("sample", {2, 7, 11, 15}, 9, {0, 1});
    run("duplicates", {3, 3}, 6, {0, 1});
    run("negative", {8, -1, 2, -5}, -6, {1, 3});
    run("skip first", {3, 2, 4}, 6, {1, 2});
    return suite.finish();
}
