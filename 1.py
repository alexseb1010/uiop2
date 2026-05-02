#include <iostream>
#include <cmath>

using namespace std;

int main() {
    double a, b;
    cout << "Введіть число a: ";
    cin >> a;
    cout << "Введіть степінь b: ";
    cin >> b;

    // pow(a, b) — піднесення а до степеня b
    cout << "Результат: " << pow(a, b) << endl;

    return 0;
}
