#ifndef S64_C_API_H
#define S64_C_API_H
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif

typedef struct {
    unsigned long long id;
    unsigned char  version, revision, role, reserved, cls;
    unsigned int   engine, local;
} s64_fields;

int  s64_init(void);
int  s64_validate_hex(const char *text, s64_fields *out, int *stage);
unsigned long long s64_build_id(unsigned cls, unsigned engine,
                                unsigned local, unsigned role);
int  s64_route(unsigned cls, unsigned engine, char *target, size_t n);
int  s64_can_allocate(unsigned cls, unsigned engine);
int  s64_add_engine(unsigned cls, unsigned engine, const char *physical, int reachable);
int  s64_add_engine_ex(unsigned cls, unsigned engine, const char *dest, int status, int reachable);
void s64_set_log_level(int level);
int  s64_set_log_file(const char *path);
const char *s64_code_name(int code);
int  s64_code_severity(int code);

#ifdef __cplusplus
}
#endif
#endif
