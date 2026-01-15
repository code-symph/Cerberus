#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <cerberus.h>
#include <types.h>

namespace py = pybind11;

PYBIND11_MODULE(_cerberus, m) {
    m.doc() = "Cerberus C++ 核心的 Python 绑定";

    py::class_<PortResult>(m, "PortResult")
        .def_readonly("port", &PortResult::port)
        .def_readonly("is_open", &PortResult::is_open)
        .def_readonly("banner", &PortResult::banner)
        .def_readonly("latency_ms", &PortResult::latency_ms)
        .def("__repr__", [](const PortResult &p) {
            return "<PortResult port=" + std::to_string(p.port) + 
                   " open=" + (p.is_open ? "True" : "False") + 
                   " banner='" + p.banner + "'>";
        });

    py::class_<Cerberus>(m, "Cerberus")
        .def(py::init<>(), "Cerberus 核心类构造函数")
        .def("greet", &Cerberus::greet, "问候指定名称的函数")
        .def("scan_target", &Cerberus::scan_target, 
             "执行 TCP 连接扫描和 Banner 抓取",
             py::arg("target"), 
             py::arg("ports"), 
             py::arg("concurrency") = 50, 
             py::arg("timeout_ms") = 1000);
}