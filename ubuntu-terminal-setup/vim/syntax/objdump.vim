" Vim syntax file for RISC-V ELF objdump (.dump)
" Language: RISC-V objdump -d -S

if exists("b:current_syntax")
    finish
endif

syn case match

" 1. 파일 헤더 / 섹션 헤더
syn match objdumpFileHeader    '^.*:\s\+file format .*$'
syn match objdumpSectionHeader '^Disassembly of section .*:$'

" 2. 심볼/함수 라벨 줄: 00000004 <main>:
syn match objdumpLabelLine     '^[0-9a-fA-F]\+\s\+<[^>]\+>:$' contains=objdumpLabelAddr,objdumpLabelName
syn match objdumpLabelAddr     '^[0-9a-fA-F]\+' contained
syn match objdumpLabelName     '<[^>]\+>' contained

" 3. 디스어셈블리 줄 체인: PC주소 -> 기계어(hex) -> 명령어(opcode) -> 피연산자(operands)
syn match objdumpAddr          '^\s*[0-9a-fA-F]\+:' nextgroup=objdumpHex skipwhite
syn match objdumpHex           '\<[0-9a-fA-F]\{4,8\}\>' contained nextgroup=objdumpOpAlu,objdumpOpMem,objdumpOpBranch skipwhite

" 명령어 카테고리 (Vim은 나중에 정의된 규칙이 우선: 일반 ALU -> 메모리 -> 분기/점프)
syn match objdumpOpAlu         '\<[a-z][a-z0-9_.]*\>' contained nextgroup=objdumpOperands skipwhite
syn match objdumpOpMem         '\<\(lb\|lh\|lw\|ld\|lbu\|lhu\|lwu\|sb\|sh\|sw\|sd\|flw\|fsw\|fld\|fsd\|lr\.\w\+\|sc\.\w\+\|amo\w\+\.\w\+\)\>' contained nextgroup=objdumpOperands skipwhite
syn match objdumpOpBranch      '\<\(j\|jr\|jal\|jalr\|ret\|call\|tail\|beq\|bne\|blt\|bge\|bltu\|bgeu\|beqz\|bnez\|blez\|bgez\|bltz\|bgtz\|bgt\|ble\|bgtu\|bleu\|ecall\|ebreak\|mret\|sret\|wfi\)\>' contained nextgroup=objdumpOperands skipwhite

" 피연산자 영역 (opcode 뒤쪽 줄 끝까지)
syn match objdumpOperands      '[^\n]*$' contained contains=objdumpRegGen,objdumpRegSpec,objdumpImm,objdumpTargetAddr,objdumpTarget,objdumpComment,objdumpPunct

" 레지스터 (특수 레지스터 sp/ra/zero 등 vs 일반 레지스터)
syn match objdumpRegGen        '\<\(t[0-6]\|s[0-9]\|s1[01]\|a[0-7]\|x[5-9]\|x[12][0-9]\|x3[01]\|f[ts][0-9]\|f[ts]1[01]\|fa[0-7]\)\>' contained
syn match objdumpRegSpec       '\<\(zero\|ra\|sp\|gp\|tp\|fp\|x0\|x1\|x2\|x3\|x4\)\>' contained

" 즉시값 / 오프셋 / 점프 대상 16진수 주소
syn match objdumpImm           '-\?\<\(0x[0-9a-fA-F]\+\|[0-9]\+\)\>' contained
syn match objdumpTargetAddr    '\<[0-9a-fA-F]\+\>\ze\s\+<' contained

" 분기/점프 대상 심볼 <add>, <_start+0x38>
syn match objdumpTarget        '<[^>]\+>' contained

" objdump 주석 (# 800 <_stack_top>)
syn match objdumpComment       '#.*$' contained contains=objdumpTarget

" 구분자 , ( )
syn match objdumpPunct         '[,()]' contained

" 4. -S 로 끼워진 C 소스 줄 하이라이트
syn keyword objdumpCType       void int char short long unsigned signed float double static const volatile extern struct union enum typedef bool uint8_t uint16_t uint32_t int8_t int16_t int32_t size_t
syn keyword objdumpCKeyword    if else for while do switch case default break continue return goto sizeof
syn match   objdumpCComment    '//.*$'
syn region  objdumpCComment    start='/\*' end='\*/'
syn region  objdumpCString     start='"' skip='\\"' end='"'

" 하이라이트 링크 (현재 테마 / Catppuccin Mocha 와 자동 조화)
hi def link objdumpFileHeader    Comment
hi def link objdumpSectionHeader Title
hi def link objdumpLabelAddr     Constant
hi def link objdumpLabelName     Tag

hi def link objdumpAddr          Comment
hi def link objdumpHex           String
hi def link objdumpOpAlu         Statement
hi def link objdumpOpMem         Type
hi def link objdumpOpBranch      PreProc
hi def link objdumpRegSpec       Label
hi def link objdumpRegGen        Identifier
hi def link objdumpImm           Constant
hi def link objdumpTargetAddr    Constant
hi def link objdumpTarget        Function
hi def link objdumpComment       Comment
hi def link objdumpPunct         Operator

hi def link objdumpCType         Type
hi def link objdumpCKeyword      Conditional
hi def link objdumpCComment      Comment
hi def link objdumpCString       String

let b:current_syntax = "objdump"
