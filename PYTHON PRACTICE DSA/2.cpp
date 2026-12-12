 #include <iostream>
 #include <cmath>
 using namespace std;
 double power(double m, int n=2) { return pow(m, n); }
 int power(int m, int n=2) { return pow(m, n); }
 int main() {
 cout << power(2.5, 3) << endl;  // calls double version
 cout << power(3, 3) << endl;    // calls int version
 return 0;
 }