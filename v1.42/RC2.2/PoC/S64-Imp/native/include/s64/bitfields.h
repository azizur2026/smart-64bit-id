#pragma once
#include <cstdint>

namespace s64 {

constexpr int SHIFT_LOCAL = 0, SHIFT_ENGINE = 29, SHIFT_CLASS = 50,
              SHIFT_RESERVED = 54, SHIFT_ROLE = 58, SHIFT_REVISION = 59,
              SHIFT_VERSION = 63;

constexpr uint64_t MASK_LOCAL    = (1ULL << 29) - 1;
constexpr uint64_t MASK_ENGINE   = (1ULL << 21) - 1;
constexpr uint64_t MASK_CLASS    = 0xFULL;
constexpr uint64_t MASK_RESERVED = 0xFULL;
constexpr uint64_t MASK_ROLE     = 0x1ULL;
constexpr uint64_t MASK_REVISION = 0xFULL;
constexpr uint64_t MASK_VERSION  = 0x1ULL;

constexpr uint8_t  V142_VERSION  = 0;
constexpr uint8_t  V142_REVISION = 0x2;              // 0010
constexpr uint32_t ENGINE_MAX    = (1u << 21) - 1;   // 2,097,151
constexpr uint32_t LOCAL_MAX     = (1u << 29) - 1;   // 536,870,911
constexpr uint8_t  CLASS_MIN     = 1;                // 0001
constexpr uint8_t  CLASS_MAX     = 8;                // 1000
constexpr uint8_t  ROLE_DEPENDENT = 0;
constexpr uint8_t  ROLE_SELF      = 1;

struct Fields {
    uint8_t  version = 0, revision = 0, role = 0, reserved = 0, cls = 0;
    uint32_t engine = 0, local = 0;
};

inline Fields extract(uint64_t id) {
    Fields f;
    f.version  = (uint8_t)((id >> SHIFT_VERSION)  & MASK_VERSION);
    f.revision = (uint8_t)((id >> SHIFT_REVISION) & MASK_REVISION);
    f.role     = (uint8_t)((id >> SHIFT_ROLE)     & MASK_ROLE);
    f.reserved = (uint8_t)((id >> SHIFT_RESERVED) & MASK_RESERVED);
    f.cls      = (uint8_t)((id >> SHIFT_CLASS)    & MASK_CLASS);
    f.engine   = (uint32_t)((id >> SHIFT_ENGINE)  & MASK_ENGINE);
    f.local    = (uint32_t)((id >> SHIFT_LOCAL)   & MASK_LOCAL);
    return f;
}

inline uint64_t build(uint8_t cls, uint32_t engine, uint32_t local,
                      uint8_t role = ROLE_SELF) {
    return ((uint64_t)V142_VERSION  << SHIFT_VERSION)
         | ((uint64_t)V142_REVISION << SHIFT_REVISION)
         | ((uint64_t)role          << SHIFT_ROLE)
         | ((uint64_t)0             << SHIFT_RESERVED)
         | ((uint64_t)(cls    & MASK_CLASS)  << SHIFT_CLASS)
         | ((uint64_t)(engine & MASK_ENGINE) << SHIFT_ENGINE)
         | ((uint64_t)(local  & MASK_LOCAL)  << SHIFT_LOCAL);
}

inline uint32_t shard_key(uint8_t cls, uint32_t engine) {
    return ((uint32_t)(cls & MASK_CLASS) << 21) | (engine & MASK_ENGINE);
}

} // namespace s64
