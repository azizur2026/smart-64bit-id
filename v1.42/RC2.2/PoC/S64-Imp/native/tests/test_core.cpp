#include "s64/controller.h"
#include <cstdio>
#include <string>

static int g_fail = 0, g_total = 0;
#define CHECK(cond, label) do { ++g_total; if (!(cond)) { \
    std::printf("FAIL %-18s\n", label); ++g_fail; } } while (0)

static void expect(s64::Controller &c, const char *hex, int code, const char *label) {
    s64::Result r = c.validate_hex(hex);
    ++g_total;
    if (r.code != code) {
        std::printf("FAIL %-18s got E%03d want E%03d\n", label, r.code, code);
        ++g_fail;
    }
}

int main() {
    s64::v142::ControllerImpl c;
    c.log().set_level(0);   // silent for tests

    // Canonical valid
    s64::Result v = c.validate_hex("1404000540000001");
    CHECK(v.ok && v.f.cls == 1 && v.f.engine == 42 && v.f.local == 1 && v.f.role == 1,
          "V-CLASS-0001");
    s64::Result v5 = c.validate_hex("1414000540000005");
    CHECK(v5.ok && v5.f.cls == 5, "V-CLASS-0101");

    // Input format
    expect(c, "0x1404000540000001",       11, "V-IN-01");
    expect(c, " 1404000540000001",        11, "V-IN-02");
    expect(c, "140400054000000G",         11, "V-IN-03");
    expect(c, "1404 0005 4000 0001",      11, "V-IN-04");
    expect(c, "14-04-00-05-40-00-00-01",  11, "V-IN-05");
    expect(c, "14040005@0000001",         11, "V-IN-06");
    expect(c, "xyz",                      11, "V-IN-06b");
    expect(c, "140400054000000",           1, "V-IN-07");
    expect(c, "14040005400000001",         1, "V-IN-08");
    expect(c, "",                          1, "V-IN-09");

    // Profile
    expect(c, "9404000540000001",          2, "V-PRO-01");
    expect(c, "0404000540000001",          2, "V-PRO-02");
    expect(c, "0C00000540000001",          2, "V-PRO-03");
    expect(c, "1C04000540000001",          2, "V-PRO-04");
    expect(c, "3C04000540000001",          2, "V-PRO-05");

    // Field
    expect(c, "1444000540000001",          3, "V-FLD-01");
    expect(c, "17C4000540000001",          3, "V-FLD-02");
    expect(c, "1400000540000001",          4, "V-FLD-03");
    expect(c, "1424000540000001",          5, "V-FLD-04");
    expect(c, "143C000540000001",          5, "V-FLD-05");
    expect(c, "1464000540000001",          3, "V-FLD-06");

    // Serialization / shard
    CHECK(s64::build(1, 42, 7, 1) == 0x1404000540000007ULL, "V-SER-01");
    CHECK(s64::build(1, 42, 1, 1) == 0x1404000540000001ULL, "build-canonical");
    CHECK(s64::shard_key(1, 42) == 0x20002A,               "shard-key");

    // Routing
    c.add_engine({1, 42, "engine_a", true});
    c.add_engine({5, 42, "engine_b", true});
    c.add_engine({1, 43, "engine_a", false});
    std::string t;
    CHECK(c.route(1, 42, &t).ok && t == "engine_a",        "route-human");
    CHECK(c.route(5, 42, &t).ok && t == "engine_b",        "route-org");
    CHECK(c.route(1, 44, &t).code == 13,                   "route-missing");
    CHECK(c.route(1, 43, &t).code == 14,                   "route-unreachable");

    std::printf("%d/%d checks passed\n", g_total - g_fail, g_total);
    return g_fail == 0 ? 0 : 1;
}
