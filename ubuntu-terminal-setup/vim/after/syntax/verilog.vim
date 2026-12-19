" Verilog / SystemVerilog 키워드를 역할별로 나눠 색 구분 (원래는 module, logic, task 가 전부 같은 색)
" 색 자체는 ~/.vimrc 의 s:VlogColors() 에서 지정 (테마를 바꿔도 다시 칠함)

" 구조 경계 : module / class / interface ... 시작과 끝
syntax keyword vlogBlock  module endmodule macromodule interface endinterface class endclass
syntax keyword vlogBlock  package endpackage program endprogram
" 메서드 : task / function
syntax keyword vlogMethod task endtask function endfunction
" 실행 블록 : initial / always ...
syntax keyword vlogProc   initial always always_ff always_comb always_latch final
" 데이터 타입
syntax keyword vlogType   logic bit byte int integer shortint longint wire reg real shortreal string void
" 포트 방향
syntax keyword vlogDir    input output inout ref
" 구분선 주석 : ////////////// , // ====== , // ------ 처럼 기호가 5개 이상 이어지는 줄
syntax match   vlogSeparator "^\s*//\s*[/=\-*#~]\{5,}.*$"
