#!/bin/bash
# render.sh file.pptx 1,2,3
W=$(wslpath -w $PWD); timeout 250 powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$W\\export.ps1" -src "$W\\$1" -outdir "$W" -slides "$2" -prefix q 2>&1 | head -5
