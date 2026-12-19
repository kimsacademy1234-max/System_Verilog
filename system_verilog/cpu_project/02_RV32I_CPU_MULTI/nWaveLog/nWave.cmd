wvSetPosition -win $_nWave1 {("G1" 0)}
wvOpenFile -win $_nWave1 \
           {/home/hedu20/Ahnsung/systemverilog/08_RV32I_CPU_Multi/novas.fsdb}
wvRestoreSignal -win $_nWave1 "signal.rc" -overWriteAutoAlias on -appendSignals \
           on
verdiSetActWin -win $_nWave1
