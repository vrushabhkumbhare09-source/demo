#include <iostream>
   using namespace std;
   class student{
       public:
       int id;
       string name;
   };
int main() {
   
        student s1;
        s1.name ="vrushabh";
        s1.id =500;
        cout<<s1.name << endl;
        cout<<s1.id<< endl;
    return 0;
}