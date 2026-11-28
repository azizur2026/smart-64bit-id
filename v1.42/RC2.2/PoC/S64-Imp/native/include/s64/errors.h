#pragma once
#include <string>
#include <vector>
#include <unordered_map>

namespace s64 {

enum class Stage { Input=1, Profile=2, Field=3, Auth=4, Routing=5, Alloc=6, Admin=7 };
enum class Category { Input, Profile, Field, Auth, Routing, Admin,
                      Alloc, Retirement, Lifecycle, Conformance };

// Emission classes used by -L1/-L2/-L3
enum class Severity { Critical=1, Severe=2, Block=3, WarnHigh=4, WarnLow=5, Info=6 };

struct ErrorDef {
    int         code;
    const char *name;
    Stage       stage;
    Category    cat;
    Severity    sev;
};

class ErrorRegistry {
public:
    void add(const ErrorDef &d)      { v_.push_back(d); by_[d.code] = d; }
    void prepend(const ErrorDef &d)  { v_.insert(v_.begin(), d); by_[d.code] = d; }
    const ErrorDef *find(int code) const {
        auto it = by_.find(code);
        return it == by_.end() ? nullptr : &it->second;
    }
    const std::vector<ErrorDef> &all() const { return v_; }
private:
    std::vector<ErrorDef> v_;
    std::unordered_map<int, ErrorDef> by_;
};

} // namespace s64
