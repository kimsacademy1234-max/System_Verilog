// 타입별 경계값 테스트 (발표용)  -march=rv32i -O1
// 변수를 레지스터에만 두어 보여줄 명령만 연달아 실행된다. 타입 사이는 nop 으로 구분.
#define HIDE(x) __asm__ volatile("" : "+r"(x))      // 컴파일러가 값을 미리 계산하지 못하게
#define KEEP(x) __asm__ volatile("" : : "r"(x))     // 안 쓰는 결과도 지우지 못하게
#define FROM(m) __asm__ volatile("" : "+m"(m))      // 메모리에서 실제로 읽게
#define TO(m)   __asm__ volatile("" : : "m"(m))     // 메모리에 실제로 쓰게
#define NOP     __asm__ volatile("nop")
#define CODE(s) __attribute__((section(s), noipa))
#define REG(r)  __asm__(r)

#define MAX 0x7FFFFFFF                  // signed 최댓값
#define MIN ((int)0x80000000)           // signed 최솟값

extern char near_7ff[], near_800[], far_max[];      // 주소는 link.ld : PC 에서 +0x7FF, +0x800, +0x7FFFF7FF

CODE(".text.main") int  first(void){ return 7; }    // ROM 앞쪽 0x008
CODE(".rom_end")   void last(void){ }               // ROM 마지막 word 0x320

__attribute__((section(".text.main"), used))
void main(void){
	register int max REG("a3") = MAX, min REG("a4") = MIN;
	register int one REG("a2") = 1,   n   REG("a1") = 31, zero REG("a0") = 0;
	register int r   REG("a5");
	register char *ram REG("s0") = 0;               // data memory 시작 주소
	register void (*even)(void) REG("s1") = last;
	register void (*odd)(void)  REG("s2") = (void (*)(void))((char *)last + 1);
	register int i   REG("s3") = -2;
	register int w   REG("s4") = -1;                // 0xFFFFFFFF
	register int h   REG("s5") = 0x10000;
	register int b   REG("s6") = 0x100;
	register char *p REG("a5");
	*(signed char *)(ram + 0x10) = 0x7F;  *(signed char *)(ram + 0x11) = (signed char)0x80;
	*(short *)(ram + 0x12) = (short)0x8000;
	HIDE(max); HIDE(min); HIDE(one); HIDE(n); HIDE(zero); HIDE(ram); HIDE(even); HIDE(odd);
	HIDE(i); HIDE(w); HIDE(h); HIDE(b);
	__asm__ volatile("" : : : "memory");

	NOP;	// R
	r = max + one;                       KEEP(r);
	r = min - one;                       KEEP(r);
	r = min >> n;                        KEEP(r);
	r = min < max;                       KEEP(r);
	r = (unsigned)min < (unsigned)max;   KEEP(r);
	NOP;	// I
	r = zero + 0x7FF;                    KEEP(r);
	r = zero - 0x800;                    KEEP(r);
	r = min >> 31;                       KEEP(r);
	r = (unsigned)min >> 31;             KEEP(r);
	NOP;	// S
	*(int   *)(ram + 0xFC) = w;          TO(*(int   *)(ram + 0xFC));
	*(short *)(ram + 0x02) = h;          TO(*(short *)(ram + 0x02));
	*(char  *)(ram + 0x00) = b;          TO(*(char  *)(ram + 0x00));
	__asm__ volatile("" : : : "memory");
	NOP;	// IL
	r = *(signed char    *)(ram + 0x10); KEEP(r);
	r = *(signed char    *)(ram + 0x11); KEEP(r);
	r = *(unsigned char  *)(ram + 0x11); KEEP(r);
	r = *(short          *)(ram + 0x12); KEEP(r);
	r = *(unsigned short *)(ram + 0x12); KEEP(r);
	r = *(int            *)(ram + 0xFC); KEEP(r);
	NOP;	// B
	if (min < max)                     { r = 1; KEEP(r); }
	if ((unsigned)min < (unsigned)max) { r = 2; KEEP(r); }
	do { i++; HIDE(i); } while (i != 0);
	NOP;	// JAL
	last();
	first();
	NOP;	// JALR
	even();
	odd();
	NOP;	// LUI
	r = 0x123457FF;                      KEEP(r);
	r = 0x12345800;                      KEEP(r);
	r = 0x00001000;                      KEEP(r);
	r = 0xFFFFF000;                      KEEP(r);
	NOP;	// AUIPC
	p = near_7ff;                        KEEP(p);
	p = near_800;                        KEEP(p);
	p = far_max;                         KEEP(p);
	NOP;

	while (1);
}
