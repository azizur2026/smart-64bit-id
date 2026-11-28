#include "s64/logger.h"
#include <chrono>
#include <cstdio>
#include <ctime>
#include <mutex>

namespace s64 {
namespace { std::mutex g_mtx; }

const char *Logger::sev_name(Severity s) {
    switch (s) {
        case Severity::Critical: return "CRIT";
        case Severity::Severe:   return "SEV";
        case Severity::Block:    return "BLOCK";
        case Severity::WarnHigh: return "WARN-H";
        case Severity::WarnLow:  return "WARN-L";
        default:                 return "INFO";
    }
}

bool Logger::allowed(Severity s) const {
    if (level_ <= 0) return false;
    switch (s) {
        case Severity::Critical:
        case Severity::Severe:
        case Severity::Block:    return level_ >= 1;
        case Severity::WarnHigh: return level_ >= 2;
        case Severity::WarnLow:
        case Severity::Info:     return level_ >= 3;
    }
    return false;
}

void Logger::log(Severity sev, const std::string &comp, const std::string &msg) {
    if (!allowed(sev)) return;
    using namespace std::chrono;
    auto now = system_clock::now();
    auto ms  = duration_cast<milliseconds>(now.time_since_epoch()) % 1000;
    std::time_t t = system_clock::to_time_t(now);
    std::tm tm{}; gmtime_r(&t, &tm);
    char ts[64];
    std::snprintf(ts, sizeof ts, "%04d-%02d-%02dT%02d:%02d:%02d.%03dZ",
        tm.tm_year + 1900, tm.tm_mon + 1, tm.tm_mday,
        tm.tm_hour, tm.tm_min, tm.tm_sec, (int)ms.count());
    char line[2048];
    std::snprintf(line, sizeof line, "%s | %-6s | %-10s | %s\n",
        ts, sev_name(sev), comp.c_str(), msg.c_str());
    std::lock_guard<std::mutex> lk(g_mtx);
    std::fputs(line, stderr);
    if (!path_.empty()) {
        if (FILE *f = std::fopen(path_.c_str(), "a")) { std::fputs(line, f); std::fclose(f); }
    }
}
} // namespace s64
