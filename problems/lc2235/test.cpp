#include "../../common.hpp"
#include "solution.hpp"

int main() {
    Solution s;
    check(s.sum(8, 11) == 19, "positive");
    check(s.sum(-7, 7) == 0, "opposite");
    check(s.sum(-2, -9) == -11, "negative");
}
