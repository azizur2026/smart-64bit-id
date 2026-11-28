cmake_minimum_required(VERSION 3.16)
project(s64_native LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

add_library(s64 SHARED
    src/logger.cpp
    src/controller.cpp
    src/capi.cpp
)
target_include_directories(s64 PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
set_target_properties(s64 PROPERTIES OUTPUT_NAME s64)

add_executable(s64_tests tests/test_core.cpp)
target_link_libraries(s64_tests PRIVATE s64)

enable_testing()
add_test(NAME core_vectors COMMAND s64_tests)
