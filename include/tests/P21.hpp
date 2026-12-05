#pragma once
#include <algorithm>
#include <cmath>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <limits>
#include <string>
#include <vector>
#include <fde/fde.hpp>


void P21(
    double alpha = 0.5,
    double T = 1.0,
    const std::vector<std::size_t>& N_values = {16, 32, 64, 128}
){
    fde::State y0 = {0.0};

    fde::RHS func = [alpha](
        double t,
        const fde::State& y,
        fde::State& result
    ){
        result = {fde::P2_test_function(t, y, alpha)};
    };

    fde::Jacobian jac = [](
        double t,
        const fde::State& y,
        fde::SquareMatrix& J
    ){
        J(0, 0) = -1.5 * std::sqrt(y[0]);
    };

    namespace fs = std::filesystem;

    fs::path data_dir = fs::current_path() / "data/P21";
    fs::create_directories(data_dir);

    for (const std::size_t N : N_values) {

        fde::System system(func, jac, y0, alpha, T, N);

        fde::GLSolver gl;
        fde::L1Solver l1;
        fde::ABMSolver abm;
        fde::PTSolver pt;

        // Solve the system using each numerical method
        auto solve = [&](fde::Solver& solver) {
            solver.initialize(system);

            fde::Driver driver;
            return driver.solve(system, solver);
        };

        auto sol_gl  = solve(gl);
        auto sol_l1  = solve(l1);
        auto sol_abm = solve(abm);
        auto sol_pt  = solve(pt);

        const auto& y_gl  = sol_gl.get_y(0);
        const auto& y_l1  = sol_l1.get_y(0);
        const auto& y_abm = sol_abm.get_y(0);
        const auto& y_pt  = sol_pt.get_y(0);

        std::ofstream file(
            data_dir / ("N_" + std::to_string(N) + ".csv")
        );

        file << "t,analytic,gl,l1,abm,pt\n";

        file << std::setprecision(
            std::numeric_limits<double>::max_digits10
        );

        // save all solutions on the same time grid
        for (std::size_t i = 0; i <= N; i++) {

            const double t = sol_gl.get_t(i);

            file << t << ","
                 << fde::P2_test_solution(t, alpha) << ","
                 << y_gl.at(i) << ","
                 << y_l1.at(i) << ","
                 << y_abm.at(i) << ","
                 << y_pt.at(i) << "\n";
        }
    }
}