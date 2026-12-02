#include <iostream>
#include <fstream>
#include <string>
#include <cmath>


long long total_id_sum = 0;
bool end_of_input = false;



void check_number_range(std::string lower_bound, std::string upper_bound, long long& id_sum) {
    // std::cout << "in function" << std::endl;
    // if (lower_bound.substr(0, 1) == "0") {
    //     return;
    // }
    // check palindrome
    for (long long i = std::stoll(lower_bound); i <= std::stoll(upper_bound); i++) {
        std::string i_str = std::to_string(i);
        int num_length = i_str.length();
        // std::cout << num_length << std::endl;
        if (num_length % 2 == 0) {
            int exponent = pow(10, num_length/2);
            long long fh = i / exponent;
            long long sh = i % exponent;
            // std::cout << fh << " " << sh << std::endl;
            // std::string first_half = i_str.substr(0, num_length/2);
            // std::string second_half = i_str.substr(num_length/2);
            // std::cout << first_half << " " << second_half << std::endl;


            if (fh == sh) {
                id_sum += i;
            }
        }         
    }
    // std::cout << "leaving function" << std::endl;
    // std::cout << id_sum << std::endl;
    // return id_sum;
}


int main() {
    std::ifstream myFile("d2.txt");
    // std::ifstream myFile("d2t1.txt");
    if (!myFile.is_open()) {
        std::cerr << "Konnte Datei nicht öffnen!" << std::endl;
        return 1;
    }

    std::string line;
    while (std::getline(myFile, line)) {
        std::cout << "iteration" << std::endl;
        // std::cout << line << std::endl; // print the entire line


    }
    std::string delimiter = ",";
    auto pos = line.find(delimiter);

    // While there are still delimiters in the
  	// string
    while (pos != std::string::npos || end_of_input == true) {
        // std::cout << "entering loop" << std::endl;
        // Extracting the substring up to the
      	// delimiter
        std::string num_range = line.substr(0, pos);
        if (end_of_input == true) {
            num_range = line;
        } 
        auto range_delimiter_index = num_range.find("-");
        std::string lower_bound = num_range.substr(0, range_delimiter_index);
        std::string upper_bound = num_range.substr(range_delimiter_index + 1);
        check_number_range(lower_bound, upper_bound, total_id_sum);
        std::cout << "\"" << num_range << "\" " << total_id_sum << "\n";

        if (end_of_input == true) {
            break;
        }

        // Erase the extracted part from the
      	// original string
        line.erase(0, pos + delimiter.length());

        // Find the next occurrence of the
      	// delimiter
        pos = line.find(delimiter);
        std::cout << pos << std::endl;
        if (pos == std::string::npos) {
            end_of_input = true;
            std::cout << "end of input" << std::endl;
        }
        std::cout << end_of_input << std::endl;
    }
    // std::string puzzle_input = 
    std::cout << total_id_sum << std::endl;

    myFile.close();
    return 0;
}