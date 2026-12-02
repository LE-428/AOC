#include <iostream>
#include <fstream>
#include <string>

int starting_value = 50;
int zero_hit_count = 0;
int dial_index = starting_value;

int shift_dial(int& current_index, int& zero_counter, std::string& shift_operation) {
    std::string shift_direction = shift_operation.substr(0, 1);
    int shift_value = std::stoi(shift_operation.substr(1));
    // std::cout << "Shift value: " << shift_value << std::endl;
    while (shift_value > 100) {
        shift_value -= 100;
        zero_counter++;
    }
    int previous_index = current_index;
    if (shift_direction == "R") {
        current_index += shift_value;
    } else if (shift_direction == "L") {
        current_index -= shift_value;
    }
    if ((current_index < 0 || current_index > 100) && previous_index != 0) {
        // std::cout << "incrementing zero counter" << std::endl;
        zero_counter++;
    }
    current_index = current_index % 100;
    if (current_index < 0) {
        current_index += 100;
    }
    // std::cout << "old_index: " << previous_index <<" current_index: " << current_index << std::endl;
    // std::cout << "Current index: " << current_index << std::endl;
    if (current_index == 0) {
        zero_counter++;
    } 
    // std::cout << "Current zero counter: " << zero_counter << std::endl;
    return current_index, zero_counter;    
}

int main() {
    // std::ifstream myFile("d1t1.txt");
    std::ifstream myFile("d1.txt");
    if (!myFile.is_open()) {
        std::cerr << "Konnte Datei nicht öffnen!" << std::endl;
        return 1;
    }

    std::string line;
    while (std::getline(myFile, line)) {
        // std::cout << line << std::endl; // print the entire line
        dial_index, zero_hit_count = shift_dial(dial_index, zero_hit_count, line);

    }


    myFile.close();
    std::cout << "Final Index: " << dial_index << std::endl;
    std::cout << "Final Zero Counter: " << zero_hit_count << std::endl;
    return 0;
}
