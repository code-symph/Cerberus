#include <pybind11/pybind11.h>
#include <cerberus.h>

namespace py = pybind11;

PYBIND11_MODULE(_cerberus, m) {
    m.doc() = "Python bindings for the Cerberus C++ core";

    py::class_<Cerberus>(m, "Cerberus")
        .def(py::init<>(), "Cerberus core class constructor")
        .def("greet", &Cerberus::greet, "A function that greets the given name");
}