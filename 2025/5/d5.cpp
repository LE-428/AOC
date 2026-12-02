#include <iostream>
#include <fstream>
#include <string>
#include <cmath>

int range_array[]

int main() 
    std::ifstream myFile("d5.txt");
    // std::ifstream myFile("d5t1.txt");
    if (!myFile.is_open()) {
        std::cerr << "Konnte Datei nicht öffnen!" << std::endl;
        return 1;
    }

    std::string line;
    while (std::getline(myFile, line)) {
        // std::cout << "iteration" << std::endl;
        std::cout << line << std::endl; // print the entire line


    }

    std::string delimiter = "-";
    auto pos = line.find(delimiter);

    // While there are still delimiters in the
  	// string
    while (pos != std::string::npos) {  // we are still in the part of the input with the ranges of numbers being defined


    }

}