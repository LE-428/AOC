#include <iostream>
#include <fstream>
#include <string>
#include <sstream>
#include <vector>

int rows = 5;
int cols = 0;


long long run_operation_on_column(int column_index, std::vector<std::vector<std::string>> operation_array) {
    long long result = 0;
    if (operation_array[rows - 1][column_index] == "*") {
        int operand = 0;
        result = 1;
        for (int i = 0; i < rows - 1; i++) {
            operand = std::stoi(operation_array[i][column_index]);
            // std::cout << operand << std::endl;
            result = result * operand;
        }
    } else if(operation_array[rows - 1][column_index] == "+") {
        int operand = 0;
        for (int i = 0; i < rows - 1; i++) {
            operand = std::stoi(operation_array[i][column_index]);
            // std::cout << operand << std::endl;
            result = result + std::stoi(operation_array[i][column_index]);
        }

    }
    std::cout << result << std::endl;
    return result;
}

long long run_operations(std::vector<std::vector<std::string>> operation_array) {
    long long total_result = 0;
    for (int i = 0; i < cols; i++) {
        total_result = total_result + run_operation_on_column(i, operation_array);
        // std::cout << total_result << std::endl;
    }
    return total_result;
}


int main() {
    std::vector<std::vector<std::string>> operation_array;
    operation_array.resize(rows);
    std::ifstream myFile("d6.txt");
    // std::ifstream myFile("d6t1.txt");
    if (!myFile.is_open()) {
        std::cerr << "Konnte Datei nicht öffnen!" << std::endl;
        return 1;
    }

    std::string line;
    std::getline(myFile, line);
    int line_index = 0;
    std::istringstream iss(line);
    std::string token;
    while(iss >> token) {
        cols++;
        operation_array[line_index].push_back(token);
        // std::cout << operation_array[line_index][-1] << std::endl;
    }
    line_index++;
    std::cout << "num_cols: " <<cols << std::endl;
    // std::cout << line << std::endl; // print the entire line
    std::cout << "entering for loop phase" << std::endl;
    // while (std::getline(myFile, line)) {
    for (int row_index = 1; row_index < rows; row_index++) {
        // std::cout << row_index << std::endl;
        std::getline(myFile, line);
        std::cout << "entering for loop" << std::endl;
        // std::cout << "iteration" << std::endl;
        operation_array[line_index].resize(cols);
        // std::cout << line << std::endl; // print the entire line

        std::istringstream iss(line);
        std::vector<std::string> tokens;
        std::string token;

        // While there are still delimiters in the
        // string
        int col_index = 0;
        while(iss >> token) {
            operation_array[line_index][col_index] = token;
            col_index++;
            // std::cout << col_index << std::endl;
        }
        line_index++;
    }
    std::cout << "entering computation phase" << std::endl;
    // std::cout << operation_array[0][cols - 1] << std::endl;
    long long output = run_operations(operation_array);
    std::cout << output << std::endl;
    myFile.close();
    return 0;


}