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


void P20(double alpha = 0.5, double T = 1.0, std::size_t N = 1000){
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

    fs::path data_dir = fs::current_path() / "data/P20";
    fs::create_directories(data_dir);

    fde::GLSolver gl;
    fde::L1Solver l1;
    fde::ABMSolver abm;
    fde::PTSolver pt;

    struct Method {
        std::string name;
        fde::Solver& solver;
    };

    std::vector<Method> methods = {
        {"gl", gl},
        {"l1", l1},
        {"abm", abm},
        {"pt", pt}
    };

    { // analytic
        std::ofstream file(data_dir / ("solution.csv"));
        file << "t,y\n"; 
        file << std::setprecision(
            std::numeric_limits<double>::max_digits10 // 17 digits
        );
        const double dt = T / N;
        for (std::size_t i = 0; i<=N; i++){
            const double t = dt * i;
            file << t << "," << fde::P2_test_solution(t, alpha) << "\n";
        }
    }


    for (auto& method : methods) {

        std::ofstream file(data_dir / (method.name + ".csv"));

        file << "t,y\n";    
        file << std::setprecision(
            std::numeric_limits<double>::max_digits10 // 17 digits
        );
        fde::System system(func, jac, y0, alpha, T, N);

        method.solver.initialize(system);

        fde::Driver driver;
        fde::Solution solution = driver.solve(system, method.solver);
        for (std::size_t i=0; i<solution.size(); i++){
            file << solution.get_t(i) << "," << solution.get_y(0).at(i) << "\n";
        }
        
    }
}