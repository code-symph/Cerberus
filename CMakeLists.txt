cmake_minimum_required(VERSION 3.20)

if(POLICY CMP0148)
    cmake_policy(SET CMP0148 NEW)
endif()

project(Cerberus LANGUAGES CXX)

find_package(pybind11 REQUIRED)

add_subdirectory(cpp)

pybind11_add_module(_cerberus
    "${CMAKE_CURRENT_LIST_DIR}/cpp/src/bindings/bindings.cpp"
)

target_link_libraries(_cerberus PRIVATE cerberus_core)

install(TARGETS _cerberus
    LIBRARY DESTINATION cerberus
)