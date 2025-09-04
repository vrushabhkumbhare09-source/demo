#include<iostream>
   using namespace std;
   class demo{
      int x,y;
      static int z;
      public:
      void getdata(){
          cout<<"\n enter two value:";
          cin>>x>>y;
      }
      void putout(){
          cout<<"\nx="<<x <<" y="<<y;
          cout <<"static z="<<z;
      }
   };
   int demo::z;
   int main(){
    demo aa,bb;
    aa.getdata();
    bb.getdata();
    aa.putout();
    bb.putout();
    return 0;
   }