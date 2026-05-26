#include <iostream>
#include <fstream>
#include <vector>

using namespace std;

int main() {

    ifstream file("timestamps.txt");

    vector<double> timestamps;

    double t;

    // Read timestamps
    while(file >> t) {
        timestamps.push_back(t);
    }

    // Safety check
    if(timestamps.empty()) {
        cout << "No timestamps found!" << endl;
        return 0;
    }

    vector<pair<double,double>> merged;

    double start = timestamps[0];
    double end = timestamps[0];

    for(int i = 1; i < timestamps.size(); i++) {

        double current = timestamps[i];

        // Same scene if within 2 seconds
        if(current - end <= 2) {

            end = current;

        } else {

            merged.push_back({start, end});

            start = current;
            end = current;
        }
    }

    // Add final merged scene
    merged.push_back({start, end});

    cout << "\nMerged Scenes:\n\n";

    // Save merged scenes to file
    ofstream output("merged_scenes.txt");

    for(auto scene : merged) {

        cout << scene.first
             << "s -> "
             << scene.second
             << "s\n";

        output << scene.first
               << " "
               << scene.second
               << endl;
    }

    output.close();

    cout << "\nMerged scenes saved to merged_scenes.txt\n";

    return 0;
}