add_library(cerberus_core STATIC
    src/cerberus.cpp
)

target_include_directories(cerberus_core PUBLIC
    "${CMAKE_CURRENT_SOURCE_DIR}/include"
)

set_target_properties(cerberus_core PROPERTIES
    POSITION_INDEPENDENT_CODE ON
)