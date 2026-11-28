#include "s64.h"
#include "s64/controller.h"
#include <cstring>
#include <string>

namespace {
s64::Controller &ctl() { static s64::v142::ControllerImpl c; return c; }
}

extern "C" {

int s64_init(void) { (void)ctl(); return 0; }

int s64_validate_hex(const char *text, s64_fields *out, int *stage) {
    if (!text) return 1;
    s64::Result r = ctl().validate_hex(text);
    if (stage) *stage = (int)r.stage;
    if (out) {
        out->id       = (unsigned long long)r.id;
        out->version  = r.f.version;  out->revision = r.f.revision;
        out->role     = r.f.role;     out->reserved = r.f.reserved;
        out->cls      = r.f.cls;      out->engine   = r.f.engine;
        out->local    = r.f.local;
    }
    return r.code;
}

unsigned long long s64_build_id(unsigned cls, unsigned engine,
                                unsigned local, unsigned role) {
    return (unsigned long long)s64::build((uint8_t)cls, (uint32_t)engine,
                                          (uint32_t)local, (uint8_t)role);
}

int s64_route(unsigned cls, unsigned engine, char *target, size_t n) {
    std::string t;
    s64::Result r = ctl().route((uint8_t)cls, (uint32_t)engine, &t);
    if (target && n) { std::strncpy(target, t.c_str(), n - 1); target[n - 1] = '\0'; }
    return r.code;
}

int s64_add_engine(unsigned cls, unsigned engine, const char *physical, int reachable) {
    ctl().add_engine({(uint8_t)cls, (uint32_t)engine, physical ? physical : "", reachable != 0, 2});
    return 0;
}

int s64_add_engine_ex(unsigned cls, unsigned engine, const char *dest, int status, int reachable) {
    ctl().add_engine({(uint8_t)cls, (uint32_t)engine, dest ? dest : "", reachable != 0, status});
    return 0;
}

int s64_can_allocate(unsigned cls, unsigned engine) { return ctl().can_allocate((uint8_t)cls, (uint32_t)engine); }

void s64_set_log_level(int level) { ctl().log().set_level(level); }
int  s64_set_log_file(const char *path) { ctl().log().set_file(path ? path : ""); return 0; }

const char *s64_code_name(int code) {
    const s64::ErrorDef *d = ctl().errors().find(code);
    return d ? d->name : "UNREGISTERED";
}

int s64_code_severity(int code) {
    const s64::ErrorDef *d = ctl().errors().find(code);
    return d ? (int)d->sev : 0;
}

} // extern "C"
