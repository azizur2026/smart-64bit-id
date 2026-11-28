#pragma once
#include <string>
#include "s64/errors.h"

namespace s64 {

class Logger {
public:
    Logger() = default;
    void set_level(int l) { level_ = l; }   // 0=off, 1..3
    int  level() const { return level_; }
    void set_file(const std::string &p) { path_ = p; }
    void log(Severity sev, const std::string &comp, const std::string &msg);
    static const char *sev_name(Severity s);
private:
    bool allowed(Severity s) const;
    int level_ = 1;
    std::string path_;
};

} // namespace s64
