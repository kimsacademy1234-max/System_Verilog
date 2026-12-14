OUTPUT_ARCH(riscv)
ENTRY(_start)
SECTIONS {
	.text 0x0     : { *(.text.start) *(.text.main) *(.text*) }
	.rom_end 0x320 : { *(.rom_end) }      /* ROM 201 word 의 마지막 word */
	/DISCARD/ : { *(.comment) *(.riscv.attributes) *(.eh_frame*) }
}
/* AUIPC 경계 : 각 auipc 의 PC + 거리 */
near_7ff = 0x130 + 0x7FF;
near_800 = 0x138 + 0x800;
far_max  = 0x140 + 0x7FFFF7FF;
