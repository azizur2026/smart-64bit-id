#pragma once
#include <cstdint>
#include <string>
#include <vector>
#include "s64/bitfields.h"
#include "s64/errors.h"
#include "s64/logger.h"

namespace s64 {

struct EngineRow {
    uint8_t     cls;
    uint32_t    engine;
    std::string physical_id;
    bool        reachable;
    int         state = 2;    // lifecycle_state 1..8
};

struct Result {
    bool    ok = false;
    int     code = 0;
    Stage   stage = Stage::Input;
    Fields  f{};
    uint64_t id = 0;
};

class Controller {
public:
    Controller();
    virtual ~Controller() = default;

    virtual void register_errors() {}          // extension point per revision

    Result validate_hex(const std::string &text);  // stages 1-3
    Result validate_id(uint64_t id);               // stages 2-3
    Result route(uint8_t cls, uint32_t engine, std::string *target);
    int    can_allocate(uint8_t cls, uint32_t engine);

    void add_engine(const EngineRow &r) {
        for (auto &e : engines_)
            if (e.cls == r.cls && e.engine == r.engine) { e = r; return; }
        engines_.push_back(r);
    }
    const ErrorRegistry &errors() const { return err_; }
    Logger &log() { return log_; }

protected:
    void add(ErrorDef d)     { err_.add(d); }
    void prepend(ErrorDef d) { err_.prepend(d); }
    void emit(int code, const std::string &comp, const std::string &msg);

private:
    ErrorRegistry err_;
    Logger log_;
    std::vector<EngineRow> engines_;
};

namespace v142 {
class ControllerImpl : public Controller {
public:
    ControllerImpl() { register_errors(); }
    void register_errors() override;
};
} // namespace v142
} // namespace s64
