" C 키워드를 SystemVerilog 와 같은 역할별 색으로 (색 그룹 vlog* 그대로 씀 → 색은 ~/.vimrc 의 s:VlogColors())
" .h 는 cpp 로 열리는데 cpp 문법이 c 문법을 불러오므로 같이 적용됨

" 구조 경계 (module / class 와 같은 분홍 굵게)
syntax keyword vlogBlock  struct union enum typedef
" 데이터 타입 (logic / int 와 같은 노랑)
syntax keyword vlogType   void char short int long float double signed unsigned bool _Bool
syntax keyword vlogType   int8_t int16_t int32_t int64_t uint8_t uint16_t uint32_t uint64_t
syntax keyword vlogType   size_t ssize_t ptrdiff_t intptr_t uintptr_t FILE
" 한정자 (input / output 과 같은 청록)
syntax keyword vlogDir    const volatile static extern register restrict inline
" 함수 이름 : 정의 + 호출 (task / function 과 같은 파랑 굵게). if ( / while ( 같은 키워드는 키워드 색이 우선
syntax match   vlogMethod "\<\h\w*\ze\s*("
" 구분선 주석 : ////////////// , // ====== , // ------ 처럼 기호가 5개 이상 이어지는 줄
syntax match   vlogSeparator "^\s*//\s*[/=\-*#~]\{5,}.*$"
