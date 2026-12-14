python3 ${2:-v16}.py ${3:-user15}.pptx media ${2:-v16}.pptx && python3 $(ls -d /home/yns2027/.claude/skills/synced/*/pptx/scripts/office/validate.py | head -1) ${2:-v16}.pptx | tail -4
W=$(wslpath -w $PWD); rm -f q*.png; powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$W\\export.ps1" -src "$W\\${2:-v16}.pptx" -outdir "$W" -slides "$1" -prefix q 2>&1|tail -3
