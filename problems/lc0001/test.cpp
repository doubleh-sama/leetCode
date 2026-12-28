#include "../../common.hpp"
#include "solution.hpp"

int main() {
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
