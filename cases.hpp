#pragma once
#include "common.hpp"

// Keep diagnostics in the driver. solution.hpp stays ready to submit.
namespace lc {
template <class T>
string show(const T& value) {
    ostringstream os;
    if constexpr (is_same_v<T, string>) {
        os << quoted(value);
    } else if constexpr (requires { value.begin(); value.end(); }) {
        os << '[';
        size_t i = 0;
        for (const auto& element : value) {
            if (i) os << ", ";
            if (i++ == 16) { os << "..."; break; }
            os << show(element);
        }
        os << ']';
    } else {
        os << boolalpha << value;
    }
    return os.str();
}

struct Suite {
    int total = 0, passed = 0;

    template <class Expected, class F, class Normalize = identity>
    void test(string label, string input, Expected expected, F invoke, Normalize normalize = {}) {
        ++total;
        try {
            const auto start = chrono::steady_clock::now();
            auto actual = invoke();
            const double us = chrono::duration<double, micro>(chrono::steady_clock::now() - start).count();
            const bool ok = normalize(expected) == normalize(actual);
            passed += ok;
            cout << (ok ? "[PASS] " : "[FAIL] ") << total << "  " << label
                 << "  (" << fixed << setprecision(1) << us << " us)\n";
            if (!ok) {
                cout << "  input     " << input << "\n  expected  " << show(expected)
                     << "\n  actual    " << show(actual) << '\n';
            }
        } catch (const exception& ex) {
            cout << "[ERROR] " << label << ": " << ex.what() << "\n  input     " << input << '\n';
        }
        cout.flush();
    }

    int finish() const {
        cout << "\nResult: " << passed << "/" << total << " passed\n";
        return total > 0 && passed == total ? 0 : 1;
    }
};
} // namespace lc
