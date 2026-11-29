#pragma once
#include <fde/fde.hpp>


struct P21Errors {
    double final_error;
    double max_error;
};
P21Errors P21_single(
    fde::Solver& solver,
    double alpha,
    double T = 1.0,
    std::size_t N = 1000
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
        J(0, 0) = -3/2 * std::sqrt(y[0]);
    };

    fde::System system(func, jac, y0, alpha, T, N);

    solver.initialize(system);

    fde::Driver driver;
    fde::Solution solution = driver.solve(system, solver);

    P21Errors errors = {0.0, 0.0};

    const auto& times = solution.get_t();
    const auto& values = solution.get_y();

    for (std::size_t n = 0; n <= N; ++n) {

        const double t = times[n];

        const double y_exact = fde::P2_test_solution(t, alpha);

        const double error = std::abs(values[0][n] - y_exact);

        errors.max_error = std::max(errors.max_error, error);

        if (n == N)
            errors.final_error = error;
    }

    return errors;
}

void P21(){

    namespace fs = std::filesystem;

    const double lambda = 1.0;
    const double T = 1.0;

    struct AlphaCase {
        double alpha;
        std::string name;
    };

    std::vector<AlphaCase> alphas = {
        {0.3, "a03"},
        {0.5, "a05"},
        {0.8, "a08"}
    };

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

    for (const auto& alpha_case : alphas) {

        fs::path data_dir =
            fs::current_path() / "data/P21" / alpha_case.name;

        fs::create_directories(data_dir);

        for (auto& method : methods) {

            std::ofstream file(
                data_dir / (method.name + ".csv")
            );

            file << "N,h,final_error,max_error,eoc_final,eoc_max\n";
            file << std::scientific << std::setprecision(15);

            P21Errors previous = {0.0, 0.0};

            std::size_t steps = 9;
            const double exp_start = -1.0;
            const double exp_end = -4.0;
            const double exp_diff = (exp_end - exp_start) / steps;

            for (std::size_t k = 0; k <= steps; k++) {
                const double exponent = exp_start + k*exp_diff;

                const double h = std::pow(10, exponent);

                const std::size_t N = static_cast<std::size_t>(std::ceil(T / h));

                P21Errors errors = P21_single(
                    method.solver,
                    alpha_case.alpha,
                    T,
                    N
                );

                file << N << ","
                     << h << ","
                     << errors.final_error << ","
                     << errors.max_error << ",";

                // EOC for final error
                if (k > 0 &&
                    previous.final_error > 0.0 &&
                    errors.final_error > 0.0) {

                    file << std::log2(
                        previous.final_error / errors.final_error
                    );
                }

                file << ",";

                // EOC for maximum error
                if (k > 0 &&
                    previous.max_error > 0.0 &&
                    errors.max_error > 0.0) {

                    file << std::log2(
                        previous.max_error / errors.max_error
                    );
                }

                file << "\n";

                previous = errors;
            }
        }
    }
}