#include "s64/controller.h"
#include <cctype>

namespace s64 {
namespace { bool ishex(char c) {
    return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F');
} }

Controller::Controller() {
    log_.log(Severity::Info, "ctrl", "controller constructed");
}

void Controller::emit(int code, const std::string &comp, const std::string &msg) {
    const ErrorDef *d = err_.find(code);
    Severity sev = d ? d->sev : Severity::Block;
    std::string text = msg;
    if (d) { text += " ["; text += d->name; text += "]"; }
    log_.log(sev, comp, text);
}

Result Controller::validate_hex(const std::string &text) {
    Result r; r.stage = Stage::Input;
    if (text.empty())              { r.code = 1;  emit(1,  "validate", "empty input"); return r; }
    for (char c : text) if (!ishex(c)) { r.code = 11; emit(11, "validate", "non-hex or disallowed formatting"); return r; }
    if (text.size() != 16)         { r.code = 1;  emit(1,  "validate", "length != 16 hex chars"); return r; }

    uint64_t id = 0;
    for (char c : text) {
        id <<= 4;
        unsigned v = std::isdigit((unsigned char)c) ? (unsigned)(c - '0')
                                                    : (unsigned)(std::tolower((unsigned char)c) - 'a' + 10);
        id |= v;
    }
    Result v = validate_id(id);
    v.id = id;
    return v;
}

Result Controller::validate_id(uint64_t id) {
    Result r; Fields f = extract(id); r.f = f; r.id = id;

    r.stage = Stage::Profile;
    if (f.version != V142_VERSION || f.revision != V142_REVISION) {
        r.code = 2; emit(2, "profile", "unsupported profile"); return r;
    }
    r.stage = Stage::Field;
    if (f.reserved != 0)   { r.code = 3; emit(3, "field", "reserved bits nonzero"); return r; }
    if (f.cls == 0)        { r.code = 4; emit(4, "field", "class 0000"); return r; }
    if (f.cls > CLASS_MAX) { r.code = 5; emit(5, "field", "class in reserved range"); return r; }

    r.ok = true; r.code = 0; r.stage = Stage::Auth;
    log_.log(Severity::Info, "validate", "stages 1-3 ok");
    return r;
}

Result Controller::route(uint8_t cls, uint32_t engine, std::string *target) {
    Result r; r.stage = Stage::Routing;
    for (const auto &e : engines_) {
        if (e.cls == cls && e.engine == engine) {
            if (e.state < 1 || e.state > 8) { r.code = 1004; log_.log(Severity::Block, "route", "invalid lifecycle_state"); return r; }
            if (e.state == 8) { r.code = 1002; log_.log(Severity::Block, "route", "engine RETIRED_PERMANENT"); return r; }
            if (e.state != 2 && e.state != 7) {
                r.code = 1001;
                log_.log(Severity::Block, "route", std::string("engine not available (state=") + std::to_string(e.state) + ")");
                return r;
            }
            if (!e.reachable) { r.code = 14; emit(14, "route", "physical engine unreachable"); return r; }
            if (target) *target = e.physical_id;
            r.ok = true; r.code = 0;
            log_.log(Severity::Info, "route", "class=" + std::to_string(cls) + " engine=" + std::to_string(engine) + " state=" + std::to_string(e.state) + " -> " + e.physical_id);
            return r;
        }
    }
    r.code = 13; emit(13, "route", "no control-table row");
    return r;
}

int Controller::can_allocate(uint8_t cls, uint32_t engine) {
    for (const auto &e : engines_) {
        if (e.cls == cls && e.engine == engine) {
            if (e.state < 1 || e.state > 8) return 1004;
            if (e.state == 8) return 1002;
            if (e.state == 7) return 1005;
            if (e.state != 2) return 1001;
            if (!e.reachable) return 14;
            return 0;
        }
    }
    return 13;
}

namespace v142 {
void ControllerImpl::register_errors() {
    // Batch 1: 10 codes (E008 is stage-4 and lives in the Python store layer)
    add({1,  "INVALID_LENGTH",             Stage::Input,   Category::Input,   Severity::Block});
    add({11, "MALFORMED_INPUT",            Stage::Input,   Category::Input,   Severity::Block});
    add({2,  "UNSUPPORTED_PROFILE",        Stage::Profile, Category::Profile, Severity::Block});
    add({3,  "RESERVED_BITS_NONZERO",      Stage::Field,   Category::Field,   Severity::Block});
    add({4,  "CLASS_ZERO",                 Stage::Field,   Category::Field,   Severity::Severe});
    add({5,  "CLASS_RESERVED",             Stage::Field,   Category::Field,   Severity::Severe});
    add({8,  "ALLOCATION_NOT_FOUND",       Stage::Auth,    Category::Auth,    Severity::Severe});
    add({6,  "CLASS_RECORD_MISSING",       Stage::Auth, Category::Auth, Severity::Severe});
    add({7,  "CLASS_MISMATCH",             Stage::Auth, Category::Auth, Severity::Critical});
    add({9,  "ALLOCATION_CONFLICT",        Stage::Auth, Category::Auth, Severity::Critical});
    add({12, "VALIDATION_UNAVAILABLE",     Stage::Auth, Category::Auth, Severity::Severe});
    add({13, "VIRTUAL_ENGINE_NOT_FOUND",   Stage::Routing, Category::Routing, Severity::Block});
    add({14, "PHYSICAL_ENGINE_UNREACHABLE",Stage::Routing, Category::Routing, Severity::Severe});
    add({23, "COORDINATE_OUT_OF_RANGE",    Stage::Alloc,   Category::Alloc,   Severity::Block});
}
} // namespace v142
} // namespace s64
