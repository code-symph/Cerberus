add_library(cerberus_core STATIC
    src/engine/cerberus.cpp
    src/engine/scanner.cpp
    src/engine/utils.cpp
)

target_include_directories(cerberus_core PUBLIC
    "${CMAKE_CURRENT_SOURCE_DIR}/include"
)

target_compile_features(cerberus_core PUBLIC cxx_std_17)

set_target_properties(cerberus_core PROPERTIES
    POSITION_INDEPENDENT_CODE ON
)