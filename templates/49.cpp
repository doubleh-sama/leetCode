#include "../../cases.hpp"
#include "solution.hpp"

int main() {
    using Groups = vector<vector<string>>;
    lc::Suite suite;
    auto canonical = [](Groups groups) {
        for (auto& g : groups) sort(g.begin(), g.end());
        sort(groups.begin(), groups.end());
        return groups;
    };
    auto run = [&](vector<string> words, Groups expected) {
        suite.test("groups", lc::show(words), expected,
                   [&] { return Solution().groupAnagrams(words); }, canonical);
    };
    run({"bat", "tea", "eat", "tab", "x"}, {{"bat", "tab"}, {"tea", "eat"}, {"x"}});
    run({""}, {{""}});
    run({"b", "b", "a"}, {{"b", "b"}, {"a"}});
    return suite.finish();
}
