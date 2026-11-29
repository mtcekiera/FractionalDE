#pragma once
#include <fde/extra/special_functions.hpp>


#include <iomanip>
#include <iostream>
#include <fstream>
#include <vector>
#include <filesystem>


void P1_ML_extra(
    double start_exp = -3.0, double end_exp = 3.0, std::size_t steps = 100,
    double lambda = 1.0,
    std::vector<double> alphas = {0.3, 0.5, 0.8}

){
    double MU = 2.0;
    double H = 0.1;
    int N = 120;

    namespace fs = std::filesystem;
    fs::path dir = std::filesystem::current_path();
    fs::path data_dir = dir / "data/P1_ML_extra";
    fs::create_directories(data_dir);

    std::ofstream file(data_dir / "P1_ML_extra.csv");

    file << std::setprecision(
        std::numeric_limits<double>::max_digits10 // 17 digits
    );
    file << "t";
    for (auto alpha : alphas)
        file << ",ML" << std::to_string(int(10*alpha));
    file << "\n";

    
    const double exp_diff = (end_exp - start_exp) / steps;

    for(std::size_t k=0; k<=steps; k++){
        const double exponent = start_exp + k*exp_diff;
        const double t = std::pow(10,exponent);
        file << t;

        const double z = -lambda * t;
        for (auto alpha : alphas){
            const double val = 
                fde::mittag_leffler_gerrappa(z, alpha, MU, H, N);
            file << "," << val;
        }
            
        file << "\n";
    }   

    file.close();

}