W=$(wslpath -w $PWD); rm -f q*.png; powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$W\\export.ps1" -src "$W\\v16.pptx" -outdir "$W" -slides "$1" -prefix q 2>&1|tail -3
