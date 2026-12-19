// 타입별 대표 케이스 (발표용)  -march=rv32i -O0
int g    __attribute__((section(".near")));     // 0x0000_1000
int far  __attribute__((section(".far")));      // 0x1234_5000

int get(void);

__attribute__((section(".text.main"), used))
void main(void){
	int a = -16, b = 2, r;
	signed char   c  = -1;
	unsigned char uc = 0xFF;
	int   w;
	short h;
	char  d;
	int   v = 0x12345678;
	int   i = 0;
	int  *p;
	int (*fp)(void);

	// R
	r = a + b;
	r = a - b;
	r = a >> b;
	// I
	r = a + 5;
	r = a & 15;
	r = a >> 2;
	// LUI
	w = 0x12345678;
	w = 0x12345ABC;
	w = 0x80000000;
	// IL
	r = c;
	r = uc;
	r = w;
	// S
	w = v;
	h = v;
	d = v;
	// B
	if (a == b) r = 1;
	if (a <  b) r = 2;
	do { i++; } while (i < b);
	// JAL
	if (a < b) r = 1;
	else       r = 2;
	r = get();
	// JALR
	fp = get;
	r  = fp();
	// AUIPC
	p = &g;
	p = &far;

	while (1);
}

int get(void){ return 7; }
