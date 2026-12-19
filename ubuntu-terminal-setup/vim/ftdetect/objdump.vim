" RISC-V / ELF objdump (.dump) 파일 자동 인식
augroup ObjdumpFiletype
    autocmd!
    autocmd BufRead,BufNewFile *.dump setfiletype objdump
augroup END
