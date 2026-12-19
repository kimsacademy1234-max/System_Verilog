




int adder (int a,int b); // 함수를 부르려고 하면 원형을 선언해야한다.

void main(void){
	int a=0;
	int sum = 0;
	int lui = 0;
	while (a<10){
		a=a+1;
		sum = adder(a,sum);
	}


	lui = 0x12345678;

}

int adder(int a, int b){
	return a+b;
};




















