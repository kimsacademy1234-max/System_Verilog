" 내장 markdown 문법에 표(|) 색 추가 : ~/.vimrc 의 s:MdColors() 에서 색 지정
" 표 구분 줄 |---|:---:|  → 흐리게
syntax match mdTableSep  /^\s*|\?\s*:\?-\{3,}:\?\s*\(|\s*:\?-\{3,}:\?\s*\)*|\?\s*$/
" 표 칸 구분 |  → 흐리게 (코드 블록 안은 제외)
syntax match mdTablePipe /|/ containedin=ALLBUT,markdownCode,markdownCodeBlock,mdTableSep
" 표 머리줄 (바로 다음 줄이 구분 줄인 | 줄) → 굵게
syntax match mdTableHead /^\s*|.*|\s*\ze\n\s*|\?\s*:\?-\{3,}/ contains=mdTablePipe
