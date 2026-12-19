wvSetPosition -win $_nWave1 {("G1" 0)}
wvOpenFile -win $_nWave1 \
           {/home/hedu20/Ahnsung/systemverilog/10_APB_PROJECT/novas.fsdb}
wvRestoreSignal -win $_nWave1 "signal.rc" -overWriteAutoAlias on -appendSignals \
           on
wvResizeWindow -win $_nWave1 857 20 845 898
wvResizeWindow -win $_nWave1 853 2 1699 898
verdiSetActWin -win $_nWave1
wvSelectGroup -win $_nWave1 {DUT}
wvSelectGroup -win $_nWave1 {PC_COUNTER}
wvSelectGroup -win $_nWave1 {imm_extends}
wvSelectGroup -win $_nWave1 {Control_unit}
wvSelectGroup -win $_nWave1 {Control_unit}
wvSelectGroup -win $_nWave1 {debug}
wvSelectGroup -win $_nWave1 {DATA_PATH}
wvSelectGroup -win $_nWave1 {ALU}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {REGISTER_FILE}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvZoomAll -win $_nWave1
wvZoom -win $_nWave1 0.000000 1304675.419402
wvZoom -win $_nWave1 0.000000 161775.945513
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 3 )} 
wvSetCursor -win $_nWave1 44131.439549 -snap {("REGISTER_FILE" 3)}
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvSelectSignal -win $_nWave1 {( "imm_extends" 1 )} 
wvSelectSignal -win $_nWave1 {( "imm_extends" 1 )} 
wvSetRadix -win $_nWave1 -format Hex
wvResizeWindow -win $_nWave1 0 0 845 898
wvResizeWindow -win $_nWave1 10 128 1699 898
wvResizeWindow -win $_nWave1 0 0 845 898
wvResizeWindow -win $_nWave1 10 128 1699 898
wvResizeWindow -win $_nWave1 0 0 845 898
wvZoomOut -win $_nWave1
wvSetCursor -win $_nWave1 23808.900601 -snap {("imm_extends" 1)}
wvSetCursor -win $_nWave1 59882.992420 -snap {("imm_extends" 0)}
wvSetCursor -win $_nWave1 55073.113510 -snap {("imm_extends" 0)}
wvSetCursor -win $_nWave1 54592.125620 -snap {("PC_COUNTER" 5)}
wvResizeWindow -win $_nWave1 -5 8 1699 898
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 12
wvSelectGroup -win $_nWave1 {summary}
wvSelectGroup -win $_nWave1 {summary}
wvSelectGroup -win $_nWave1 {summary}
wvScrollDown -win $_nWave1 0
wvSelectGroup -win $_nWave1 {summary}
wvScrollDown -win $_nWave1 37
wvSelectGroup -win $_nWave1 {DATA_MEMORY}
wvSelectGroup -win $_nWave1 {DATA_MEMORY}
wvSelectGroup -win $_nWave1 {DATA_MEMORY}
wvScrollUp -win $_nWave1 45
wvSelectGroup -win $_nWave1 {REGISTER_FILE}
wvScrollUp -win $_nWave1 15
wvSelectGroup -win $_nWave1 {DATA_PATH}
wvSelectGroup -win $_nWave1 {ALU}
wvSelectGroup -win $_nWave1 {debug}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectSignal -win $_nWave1 {( "PC_COUNTER" 4 )} 
wvSetPosition -win $_nWave1 {("PC_COUNTER" 4)}
wvExpandBus -win $_nWave1
wvSetPosition -win $_nWave1 {("summary" 0)}
wvSelectGroup -win $_nWave1 {PC_COUNTER}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectGroup -win $_nWave1 {PC_COUNTER}
wvSelectGroup -win $_nWave1 {DUT}
wvSelectGroup -win $_nWave1 {DUT}
wvSelectGroup -win $_nWave1 {imm_extends}
wvZoom -win $_nWave1 0.000000 3806159.663361
wvZoom -win $_nWave1 0.000000 1074518.720848
wvZoom -win $_nWave1 0.000000 224213.653664
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 0.000000 201711.344741
wvSetCursor -win $_nWave1 134425.683174 -snap {("CPU" 4)}
wvSelectSignal -win $_nWave1 {( "summary/RAM" 8 )} 
wvSetCursor -win $_nWave1 155252.197468 -snap {("RAM" 8)}
wvSetCursor -win $_nWave1 144329.200461 -snap {("RAM" 7)}
wvSetCursor -win $_nWave1 155252.197468 -snap {("RAM" 8)}
wvSetCursor -win $_nWave1 145057.400261 -snap {("RAM" 7)}
wvSetCursor -win $_nWave1 164136.235034 -snap {("RAM" 7)}
wvSetCursor -win $_nWave1 145494.320141 -snap {("RAM" 7)}
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 657127.499978 756162.672847
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvGetSignalOpen -win $_nWave1
wvGetSignalSetScope -win $_nWave1 \
           "/tb_RV32I_TOP/DUT/U_APB_REQUESTER/U_APB_CONTROLLER"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_APB_REQUESTER/U_MUX_6X1"
wvGetSignalSetScope -win $_nWave1 \
           "/tb_RV32I_TOP/DUT/U_APB_REQUESTER/U_APB_CONTROLLER"
wvGetSignalSetScope -win $_nWave1 \
           "/tb_RV32I_TOP/DUT/U_APB_REQUESTER/U_ADDR_DECODER"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_APB_REQUESTER"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_INSTRUCTION_MEM"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_APB_RAM"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/unnamed\$\$_0"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_RV32I_CPU"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH"
wvSelectGroup -win $_nWave1 {REGISTER_FILE}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectGroup -win $_nWave1 {REGISTER_FILE}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectGroup -win $_nWave1 {DATA_PATH}
wvSelectSignal -win $_nWave1 {( "DATA_PATH" 3 )} 
wvSelectSignal -win $_nWave1 {( "DATA_PATH" 4 )} 
wvSelectGroup -win $_nWave1 {ALU}
wvSelectSignal -win $_nWave1 {( "ALU" 2 )} 
wvSelectSignal -win $_nWave1 {( "ALU" 1 )} 
wvSelectSignal -win $_nWave1 {( "ALU" 3 )} 
wvSelectSignal -win $_nWave1 {( "ALU" 3 )} 
wvSelectSignal -win $_nWave1 {( "ALU" 2 )} 
wvSelectGroup -win $_nWave1 {ALU}
wvSelectSignal -win $_nWave1 {( "ALU" 1 )} 
wvSelectSignal -win $_nWave1 {( "ALU" 3 )} 
wvSelectSignal -win $_nWave1 {( "ALU" 1 )} 
wvSelectSignal -win $_nWave1 {( "DATA_PATH" 3 )} 
wvSelectSignal -win $_nWave1 {( "DATA_PATH" 4 )} 
wvSelectSignal -win $_nWave1 {( "DATA_PATH" 3 )} 
wvResizeWindow -win $_nWave1 0 0 845 898
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvSetCursor -win $_nWave1 607481.227805 -snap {("RAM" 3)}
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvSelectSignal -win $_nWave1 {( "summary/RAM" 7 )} 
wvGetSignalOpen -win $_nWave1
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_INSTRUCTION_MEM"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_RV32I_CPU"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_APB_REQUESTER"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_APB_RAM"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_APB_REQUESTER"
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT"
wvZoom -win $_nWave1 0.000000 266044.116107
wvSetCursor -win $_nWave1 105215.187161 -snap {("APB_REQUESTER" 0)}
wvSetCursor -win $_nWave1 -begin
wvSetCursor -win $_nWave1 355727.537544 -snap {("ALU" 4)}
wvResizeWindow -win $_nWave1 -5 8 1699 898
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 0.000000 1223670.669762
wvZoom -win $_nWave1 0.000000 213811.048435
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 0.000000 247619.438043
wvZoomOut -win $_nWave1
wvSelectSignal -win $_nWave1 {( "summary/RAM" 7 )} 
wvSelectGroup -win $_nWave1 {DATA_PATH}
wvSelectSignal -win $_nWave1 {( "summary/CPU" 2 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 1 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 3 )} 
wvSelectGroup -win $_nWave1 {summary}
wvSelectSignal -win $_nWave1 {( "summary/CPU" 1 )} 
wvSelectGroup -win $_nWave1 {ALU}
wvSelectSignal -win $_nWave1 {( "summary/CPU" 1 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 3 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 8 )} 
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvSetCursor -win $_nWave1 949714.407859 -snap {("CPU" 4)}
wvSetCursor -win $_nWave1 752334.003816 -snap {("CPU" 3)}
wvZoomIn -win $_nWave1
wvZoomIn -win $_nWave1
wvZoomIn -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 134447.521595 513475.109068
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 3367188.040634 5013563.467525
wvZoom -win $_nWave1 4249217.330708 4347880.984449
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvSetCursor -win $_nWave1 4245976.033779 -snap {("CPU" 1)}
wvSetCursor -win $_nWave1 4284729.122325 -snap {("RAM" 1)}
wvZoom -win $_nWave1 4229733.930492 4371638.622371
wvGetSignalOpen -win $_nWave1
wvGetSignalSetScope -win $_nWave1 "/tb_RV32I_TOP/DUT/U_RV32I_CPU"
wvSetPosition -win $_nWave1 {("summary" 1)}
wvSetPosition -win $_nWave1 {("summary" 1)}
wvAddSignal -win $_nWave1 -clear
wvAddSignal -win $_nWave1 -group {"DUT" \
{/tb_RV32I_TOP/clk} \
{/tb_RV32I_TOP/DUT/U_INSTRUCTION_MEM/instr\[31:0\]} \
}
wvCollapseGroup -win $_nWave1 "DUT"
wvAddSignal -win $_nWave1 -group {"PC_COUNTER" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/U_PC_COUNT/pc\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/opcode\[6:0\]} -color ID_CYAN7 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/alu_config\[6:0\]} -color ID_BLUE7 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/c_cycle\[2:0\]} -color ID_CYAN7 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/c_cycle\[2\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/c_cycle\[1\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/c_cycle\[0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/ir_en} \
}
wvCollapseGroup -win $_nWave1 "PC_COUNTER"
wvAddSignal -win $_nWave1 -group {"imm_extends" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/U_IMM_EXTEND/imm_extend\[31:0\]} -color ID_RED7 \
}
wvCollapseGroup -win $_nWave1 "imm_extends"
wvAddSignal -win $_nWave1 -group {"Control_unit" \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/dwe} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/write_en} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/branch} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/jalr_src} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/jal_src} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/alu_src} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/wb_src\[2:0\]} \
}
wvCollapseGroup -win $_nWave1 "Control_unit"
wvAddSignal -win $_nWave1 -group {"debug" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/dbg_mem_control\[5:0\]} -color ID_GREEN7 \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/daddr\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/dwdata\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/PRDATA0\[31:0\]} \
}
wvCollapseGroup -win $_nWave1 "debug"
wvAddSignal -win $_nWave1 -group {"DATA_PATH" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/rd} -color ID_YELLOW5 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/rs1} -color ID_YELLOW5 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/rs2} -color ID_YELLOW5 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/WD\[31:0\]} -color ID_YELLOW5 \
}
wvCollapseGroup -win $_nWave1 "DATA_PATH"
wvAddSignal -win $_nWave1 -group {"ALU" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/ALU/alu_0\[31:0\]} -color ID_ORANGE7 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/ALU/alu_1\[31:0\]} -color ID_RED7 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/ALU/alu_result\[31:0\]} -color ID_RED7 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/ALU/b_taken} \
}
wvCollapseGroup -win $_nWave1 "ALU"
wvAddSignal -win $_nWave1 -group {"APB_REQUESTER" \
}
wvAddSignal -win $_nWave1 -group {"APB_REQUESTER/CPU_IF" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/transfer} -color ID_PURPLE5 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/wreq} -color ID_PURPLE5 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/wdata\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/ADDR\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PREADY} -color ID_GREEN5 \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PRDATA\[31:0\]} -color ID_GREEN5 \
}
wvCollapseGroup -win $_nWave1 "APB_REQUESTER/CPU_IF"
wvAddSignal -win $_nWave1 -group {"APB_REQUESTER/APB_CONTROLLER" \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/U_APB_CONTROLLER/c_state\[1:0\]} -color ID_CYAN5 \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/U_APB_CONTROLLER/ADDR_DEC\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/U_APB_CONTROLLER/done} \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/mux_sel\[2:0\]} \
}
wvCollapseGroup -win $_nWave1 "APB_REQUESTER/APB_CONTROLLER"
wvAddSignal -win $_nWave1 -group {"APB_REQUESTER/APB_BUS" \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PSELx\[5:0\]} -color ID_ORANGE5 \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PENABLE} -color ID_ORANGE5 \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PWRITE} \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PADDR\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PWDATA\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PREADY_SLAVE\[5:0\]} -color ID_GREEN5 \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/PRDATA0\[31:0\]} \
}
wvCollapseGroup -win $_nWave1 "APB_REQUESTER/APB_BUS"
wvAddSignal -win $_nWave1 -group {"APB_REQUESTER/APB_RAM" \
{/tb_RV32I_TOP/DUT/U_APB_RAM/PSEL0} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/PENABLE} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/PREADY} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/dbg_mem_control\[5:0\]} -color ID_GREEN7 \
}
wvCollapseGroup -win $_nWave1 "APB_REQUESTER/APB_RAM"
wvCollapseGroup -win $_nWave1 "APB_REQUESTER"
wvAddSignal -win $_nWave1 -group {"REGISTER_FILE" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[0\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[1\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[2\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[3\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[4\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[5\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[6\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[7\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[8\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[9\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[10\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[11\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[12\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[13\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[14\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[15\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[16\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[17\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[18\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[19\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[20\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[21\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[22\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[23\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[24\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[25\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[26\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[27\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[28\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[29\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[30\]\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/REGISTER_FILE/register\[31\]\[31:0\]} \
}
wvCollapseGroup -win $_nWave1 "REGISTER_FILE"
wvAddSignal -win $_nWave1 -group {"DATA_MEMORY" \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[0\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[1\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[2\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[3\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[4\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[5\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[6\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[7\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[8\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[9\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[10\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[11\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[12\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[13\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[14\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[15\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[16\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[17\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[18\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[19\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[20\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[21\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[22\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[23\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[24\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[25\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[26\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[27\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[28\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[29\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[30\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[31\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[32\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[33\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[34\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[35\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[36\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[37\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[38\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[39\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[40\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[41\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[42\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[43\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[44\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[45\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[46\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[47\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[48\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[49\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[50\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[51\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[52\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[53\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[54\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[55\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[56\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[57\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[58\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[59\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[60\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[61\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[62\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[63\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[64\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[65\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[66\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[67\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[68\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[69\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[70\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[71\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[72\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[73\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[74\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[75\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[76\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[77\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[78\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[79\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[80\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[81\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[82\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[83\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[84\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[85\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[86\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[87\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[88\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[89\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[90\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[91\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[92\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[93\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[94\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[95\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[96\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[97\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[98\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[99\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[100\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[101\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[102\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[103\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[104\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[105\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[106\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[107\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[108\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[109\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[110\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[111\]\[7:0\]} \
}
wvAddSignal -win $_nWave1 -group {"DATA_MEMORY/SWAP STACK" \
}
wvAddSignal -win $_nWave1 -group {"DATA_MEMORY" {/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[112\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[113\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[114\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[115\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[116\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[117\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[118\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[119\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[120\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[121\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[122\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[123\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[124\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[125\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[126\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[127\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[128\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[129\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[130\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[131\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[132\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[133\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[134\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[135\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[136\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[137\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[138\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[139\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[140\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[141\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[142\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[143\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[144\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[145\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[146\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[147\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[148\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[149\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[150\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[151\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[152\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[153\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[154\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[155\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[156\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[157\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[158\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[159\]\[7:0\]} \
}
wvAddSignal -win $_nWave1 -group {"DATA_MEMORY/BUBLLE STACK" \
}
wvAddSignal -win $_nWave1 -group {"DATA_MEMORY" {/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[160\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[161\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[162\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[163\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[164\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[165\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[166\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[167\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[168\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[169\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[170\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[171\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[172\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[173\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[174\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[175\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[176\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[177\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[178\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[179\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[180\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[181\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[182\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[183\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[184\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[185\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[186\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[187\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[188\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[189\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[190\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[191\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[192\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[193\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[194\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[195\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[196\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[197\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[198\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[199\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[200\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[201\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[202\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[203\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[204\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[205\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[206\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[207\]\[7:0\]} \
}
wvAddSignal -win $_nWave1 -group {"DATA_MEMORY/MAIN STACK" \
}
wvAddSignal -win $_nWave1 -group {"DATA_MEMORY" {/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[208\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[209\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[210\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[211\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[212\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[213\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[214\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[215\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[216\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[217\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[218\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[219\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[220\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[221\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[222\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[223\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[224\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[225\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[226\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[227\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[228\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[229\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[230\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[231\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[232\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[233\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[234\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[235\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[236\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[237\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[238\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[239\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[240\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[241\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[242\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[243\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[244\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[245\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[246\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[247\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[248\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[249\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[250\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[251\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[252\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[253\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[254\]\[7:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/U_DATA_RAM/data_mem\[255\]\[7:0\]} \
}
wvCollapseGroup -win $_nWave1 "DATA_MEMORY"
wvAddSignal -win $_nWave1 -group {"summary" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/PADDR\[31:0\]} \
}
wvAddSignal -win $_nWave1 -group {"summary/CPU" \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_DATA_PATH/U_PC_COUNT/pc\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/opcode\[6:0\]} -color ID_YELLOW5 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/alu_config\[6:0\]} -color ID_YELLOW5 \
{/tb_RV32I_TOP/DUT/U_RV32I_CPU/U_CONTROL/c_cycle\[2:0\]} -color ID_YELLOW5 \
{/tb_RV32I_TOP/DUT/cpu_write} \
{/tb_RV32I_TOP/DUT/cpu_ready} \
{/tb_RV32I_TOP/DUT/cpu_transfer} \
{/tb_RV32I_TOP/DUT/cpu_wdata\[31:0\]} \
}
wvAddSignal -win $_nWave1 -group {"summary/RAM" \
{/tb_RV32I_TOP/DUT/U_APB_REQUESTER/U_APB_CONTROLLER/c_state\[1:0\]} -color ID_ORANGE5 \
{/tb_RV32I_TOP/DUT/U_APB_RAM/PCLK} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/PADDR\[31:0\]} \
{/tb_RV32I_TOP/DUT/U_APB_RAM/PWRITE} \
{/tb_RV32I_TOP/DUT/PSELx\[5:0\]} \
{/tb_RV32I_TOP/DUT/PENABLE} \
{/tb_RV32I_TOP/DUT/PWDATA\[31:0\]} \
{/tb_RV32I_TOP/DUT/PREADY_SLAVE\[5:0\]} \
}
wvAddSignal -win $_nWave1 -group {"G11" \
}
wvSelectSignal -win $_nWave1 {( "summary" 1 )} 
wvSetPosition -win $_nWave1 {("summary" 1)}
wvSetPosition -win $_nWave1 {("summary/CPU" 0)}
wvSetPosition -win $_nWave1 {("summary/CPU" 1)}
wvSetPosition -win $_nWave1 {("summary/CPU" 2)}
wvSetPosition -win $_nWave1 {("summary/CPU" 3)}
wvSetPosition -win $_nWave1 {("summary/CPU" 4)}
wvSetPosition -win $_nWave1 {("summary/CPU" 5)}
wvSetPosition -win $_nWave1 {("summary/CPU" 6)}
wvSetPosition -win $_nWave1 {("summary/CPU" 7)}
wvSetPosition -win $_nWave1 {("summary/CPU" 8)}
wvMoveSelected -win $_nWave1
wvSetPosition -win $_nWave1 {("summary/CPU" 9)}
wvSetCursor -win $_nWave1 4244795.294900 -snap {("CPU" 9)}
wvSetCursor -win $_nWave1 4274200.815889 -snap {("CPU" 8)}
wvSelectSignal -win $_nWave1 {( "summary/CPU" 9 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 8 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 9 )} 
wvSetCursor -win $_nWave1 4285266.308107 -snap {("RAM" 3)}
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 4141671.054917 4381013.553278
wvSetCursor -win $_nWave1 4274389.494441 -snap {("CPU" 9)}
wvSetCursor -win $_nWave1 4283375.638784 -snap {("RAM" 3)}
wvSetCursor -win $_nWave1 4304631.326364 -snap {("RAM" 3)}
wvSetCursor -win $_nWave1 4289424.005169 -snap {("RAM" 3)}
wvSetCursor -win $_nWave1 4294089.887808 -snap {("RAM" 3)}
wvSetCursor -win $_nWave1 4176405.959011 -snap {("RAM" 0)}
wvSetCursor -win $_nWave1 4175369.096203 -snap {("CPU" 9)}
wvSetCursor -win $_nWave1 4185219.292886 -snap {("RAM" 1)}
wvSetCursor -win $_nWave1 4175196.285734 -snap {("CPU" 9)}
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 8 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 9 )} 
wvSetCursor -win $_nWave1 4254689.101075 -snap {("CPU" 2)}
wvSetCursor -win $_nWave1 4274907.925846 -snap {("CPU" 8)}
wvSetCursor -win $_nWave1 4284585.312061 -snap {("RAM" 7)}
wvSetCursor -win $_nWave1 4274216.683973 -snap {("CPU" 8)}
wvSetCursor -win $_nWave1 4284930.932997 -snap {("RAM" 5)}
wvSetCursor -win $_nWave1 4294953.940149 -snap {("RAM" 7)}
wvSetCursor -win $_nWave1 4294608.319213 -snap {("CPU" 6)}
wvSelectSignal -win $_nWave1 {( "summary/RAM" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 6 )} 
wvSetCursor -win $_nWave1 4195760.731442 -snap {("RAM" 6)}
wvSetCursor -win $_nWave1 4204919.686253 -snap {("RAM" 7)}
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvSetCursor -win $_nWave1 4241641.910730 -snap {("APB_REQUESTER" 0)}
wvSelectSignal -win $_nWave1 {( "summary/RAM" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSetPosition -win $_nWave1 {("summary/RAM" 5)}
wvExpandBus -win $_nWave1
wvSelectSignal -win $_nWave1 {( "summary/RAM" 11 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 8 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 10 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 11 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 10 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 11 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 10 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 11 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 11 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 10 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 9 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 8 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 11 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSetPosition -win $_nWave1 {("summary/RAM" 5)}
wvCollapseBus -win $_nWave1
wvSetPosition -win $_nWave1 {("summary/RAM" 5)}
wvSelectSignal -win $_nWave1 {( "summary/RAM" 4 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 3 )} 
wvSetPosition -win $_nWave1 {("summary/RAM" 3)}
wvExpandBus -win $_nWave1
wvSetPosition -win $_nWave1 {("summary/RAM" 37)}
wvSelectSignal -win $_nWave1 {( "summary/RAM" 2 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 3 )} 
wvSetPosition -win $_nWave1 {("summary/RAM" 3)}
wvCollapseBus -win $_nWave1
wvSetPosition -win $_nWave1 {("summary/RAM" 3)}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSetPosition -win $_nWave1 {("summary/RAM" 5)}
wvSelectSignal -win $_nWave1 {( "summary/RAM" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 3 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 2 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 1 )} 
wvZoom -win $_nWave1 3991412.352877 4224360.863917
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 3978881.909503 4175332.350582
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 3959520.548341 4159233.343316
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 3889945.513268 4143155.381842
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 3828974.039499 4252392.130198
wvSelectSignal -win $_nWave1 {( "summary/RAM" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/RAM" 3 )} 
wvSetCursor -win $_nWave1 4025550.091714 -snap {("RAM" 3)}
wvZoomAll -win $_nWave1
wvZoom -win $_nWave1 1174079.422383 7061249.097473
wvZoom -win $_nWave1 3686221.861356 4230306.856599
wvZoom -win $_nWave1 3996566.371277 4069241.984360
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvSetCursor -win $_nWave1 4014538.499422 -snap {("CPU" 7)}
wvSetCursor -win $_nWave1 4044973.052193 -snap {("CPU" 4)}
wvSetCursor -win $_nWave1 4015168.179824 -snap {("CPU" 4)}
wvSetCursor -win $_nWave1 4045812.626062 -snap {("CPU" 5)}
wvSetCursor -win $_nWave1 4016637.434095 -snap {("CPU" 5)}
wvSelectSignal -win $_nWave1 {( "summary/RAM" 4 )} 
wvSetCursor -win $_nWave1 4024823.279324 -snap {("RAM" 3)}
wvSetCursor -win $_nWave1 4014538.499422 -snap {("CPU" 5)}
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSetPosition -win $_nWave1 {("summary/CPU" 7)}
wvSetPosition -win $_nWave1 {("summary/CPU" 6)}
wvSetPosition -win $_nWave1 {("summary/CPU" 5)}
wvMoveSelected -win $_nWave1
wvSetPosition -win $_nWave1 {("summary/CPU" 5)}
wvSetPosition -win $_nWave1 {("summary/CPU" 6)}
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSetCursor -win $_nWave1 4025452.959726 -snap {("RAM" 4)}
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 8 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 4 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 9 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 8 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvZoomOut -win $_nWave1
wvScrollDown -win $_nWave1 0
wvSelectGroup -win $_nWave1 {DUT}
wvSelectGroup -win $_nWave1 {PC_COUNTER}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectGroup -win $_nWave1 {imm_extends}
wvSelectSignal -win $_nWave1 {( "PC_COUNTER" 5 )} 
wvSelectSignal -win $_nWave1 {( "PC_COUNTER" 4 )} 
wvSetPosition -win $_nWave1 {("PC_COUNTER" 4)}
wvCollapseBus -win $_nWave1
wvSetPosition -win $_nWave1 {("PC_COUNTER" 4)}
wvSetPosition -win $_nWave1 {("summary/CPU" 6)}
wvSelectGroup -win $_nWave1 {debug}
wvSelectGroup -win $_nWave1 {Control_unit}
wvSelectGroup -win $_nWave1 {Control_unit}
wvSelectGroup -win $_nWave1 {debug}
wvSelectGroup -win $_nWave1 {DATA_PATH}
wvSelectGroup -win $_nWave1 {DATA_PATH}
wvSelectGroup -win $_nWave1 {ALU}
wvSelectSignal -win $_nWave1 {( "debug" 3 )} 
wvSelectSignal -win $_nWave1 {( "debug" 4 )} 
wvSelectGroup -win $_nWave1 {ALU}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {summary}
wvSetPosition -win $_nWave1 {("summary" 0)}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectGroup -win $_nWave1 {DATA_MEMORY}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_CONTROLLER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSetCursor -win $_nWave1 3893744.808940 -snap {("PC_COUNTER" 2)}
wvSetCursor -win $_nWave1 3883669.922505 -snap {("PC_COUNTER" 1)}
wvSetCursor -win $_nWave1 3892905.235070 -snap {("PC_COUNTER" 5)}
wvSetCursor -win $_nWave1 3952514.979809 -snap {("PC_COUNTER" 1)}
wvSetCursor -win $_nWave1 3893744.808940 -snap {("PC_COUNTER" 2)}
wvSetCursor -win $_nWave1 3954613.914482 -snap {("PC_COUNTER" 1)}
wvZoom -win $_nWave1 3861001.428027 3973924.113482
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 3887621.830049 3974372.542918
wvZoomOut -win $_nWave1
wvSetCursor -win $_nWave1 3964131.574287 -snap {("PC_COUNTER" 5)}
wvSetCursor -win $_nWave1 3895232.091141 -snap {("PC_COUNTER" 3)}
wvZoomOut -win $_nWave1
wvSetCursor -win $_nWave1 3885022.440457 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3875000.697454 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3885022.440457 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3893290.378435 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3886275.158333 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3895545.270610 -snap {("PC_COUNTER" 4)}
wvZoom -win $_nWave1 3878007.220355 4028583.908974
wvZoomOut -win $_nWave1
wvSelectGroup -win $_nWave1 {Control_unit}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectGroup -win $_nWave1 {Control_unit}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSetCursor -win $_nWave1 3904697.889709 -snap {("ALU" 2)}
wvSetCursor -win $_nWave1 3893608.487370 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3884258.599124 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3894043.365893 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3886867.870262 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3893391.048109 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3885345.795432 -snap {("PC_COUNTER" 4)}
wvSetCursor -win $_nWave1 3894695.683678 -snap {("PC_COUNTER" 4)}
wvSearchNext -win $_nWave1
wvSearchNext -win $_nWave1
wvSearchNext -win $_nWave1
wvSearchNext -win $_nWave1
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/CPU_IF}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_CONTROLLER}
wvScrollDown -win $_nWave1 5
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_BUS}
wvScrollDown -win $_nWave1 17
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_RAM}
wvScrollDown -win $_nWave1 4
wvScrollUp -win $_nWave1 18
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 2
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/CPU_IF" 1 )} 
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/CPU_IF" 2 )} 
wvScrollDown -win $_nWave1 5
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/CPU_IF" 3 )} 
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/CPU_IF" 1 )} 
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/CPU_IF" 3 )} 
wvSetCursor -win $_nWave1 3922962.787679 -snap {("APB_CONTROLLER" 1)}
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/CPU_IF" 4 )} 
wvSetCursor -win $_nWave1 3934269.629279 -snap {("APB_CONTROLLER" 3)}
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_BUS" 1 )} 
wvSetPosition -win $_nWave1 {("APB_REQUESTER/APB_BUS" 1)}
wvExpandBus -win $_nWave1
wvSetPosition -win $_nWave1 {("summary" 0)}
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_BUS" 1 )} 
wvSetPosition -win $_nWave1 {("APB_REQUESTER/APB_BUS" 1)}
wvCollapseBus -win $_nWave1
wvSetPosition -win $_nWave1 {("APB_REQUESTER/APB_BUS" 1)}
wvSetPosition -win $_nWave1 {("summary" 0)}
wvSetCursor -win $_nWave1 3924919.741033 -snap {("APB_BUS" 4)}
wvSetCursor -win $_nWave1 3944489.274571 -snap {("APB_BUS" 4)}
wvSetCursor -win $_nWave1 3924484.862509 -snap {("APB_BUS" 4)}
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_BUS" 4 )} 
wvScrollDown -win $_nWave1 3
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_BUS" 7 )} 
wvSetCursor -win $_nWave1 3935574.264848 -snap {("APB_BUS" 7)}
wvSetCursor -win $_nWave1 3943836.956787 -snap {("APB_BUS" 7)}
wvSetCursor -win $_nWave1 3933834.750756 -snap {("APB_BUS" 7)}
wvSetCursor -win $_nWave1 3946011.349402 -snap {("APB_BUS" 7)}
wvSetCursor -win $_nWave1 3935356.825587 -snap {("APB_BUS" 7)}
wvSetCursor -win $_nWave1 3943619.517525 -snap {("APB_BUS" 7)}
wvSetCursor -win $_nWave1 3935139.386325 -snap {("APB_BUS" 6)}
wvSetCursor -win $_nWave1 3942967.199741 -snap {("APB_BUS" 6)}
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_BUS" 4 )} 
wvSetCursor -win $_nWave1 3934704.507802 -snap {("APB_BUS" 7)}
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 0
wvSetCursor -win $_nWave1 3944924.153095 -snap {("APB_RAM" 3)}
wvSetCursor -win $_nWave1 3933399.872233 -snap {("APB_BUS" 5)}
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_BUS" 4 )} 
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_BUS" 5 )} 
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_BUS" 4 )} 
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvSelectGroup -win $_nWave1 {DATA_MEMORY}
wvScrollDown -win $_nWave1 16
wvScrollDown -win $_nWave1 15
wvScrollUp -win $_nWave1 7
wvScrollUp -win $_nWave1 5
wvScrollUp -win $_nWave1 3
wvScrollDown -win $_nWave1 5
wvScrollDown -win $_nWave1 7
wvScrollUp -win $_nWave1 4
wvScrollUp -win $_nWave1 6
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 8
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 8
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 7
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvSelectGroup -win $_nWave1 {REGISTER_FILE}
wvScrollDown -win $_nWave1 4
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 9 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 9 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 9 )} 
wvSetRadix -win $_nWave1 -format Hex
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 9 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 8 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 9 )} 
wvScrollDown -win $_nWave1 23
wvScrollDown -win $_nWave1 6
wvScrollUp -win $_nWave1 13
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 9 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 10 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 9 )} 
wvScrollDown -win $_nWave1 29
wvScrollDown -win $_nWave1 92
wvScrollDown -win $_nWave1 53
wvScrollDown -win $_nWave1 14
wvScrollDown -win $_nWave1 6
wvScrollDown -win $_nWave1 3
wvScrollDown -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvSelectSignal -win $_nWave1 {( "DATA_MEMORY" 187 )} 
wvScrollUp -win $_nWave1 40
wvScrollUp -win $_nWave1 213
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 8
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvSelectSignal -win $_nWave1 {( "APB_REQUESTER/APB_RAM" 4 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 16 )} 
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 8
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvSetCursor -win $_nWave1 5630316.094357 -snap {("REGISTER_FILE" 9)}
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvZoomIn -win $_nWave1
wvZoomIn -win $_nWave1
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 16 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 15 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 16 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 16 )} 
wvSetRadix -win $_nWave1 -format Hex
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvZoom -win $_nWave1 5552117.259713 5685670.325621
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoom -win $_nWave1 5773585.454711 5834371.095212
wvScrollDown -win $_nWave1 1
wvZoomOut -win $_nWave1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 8
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 0
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 1 )} 
wvScrollDown -win $_nWave1 25
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 1 2 3 4 5 6 7 8 9 10 11 12 13 \
           14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 1 2 3 4 5 6 7 8 9 10 11 12 13 \
           14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 )} 
wvSetRadix -win $_nWave1 -format UDec
wvSetCursor -win $_nWave1 5752148.651514 -snap {("DATA_MEMORY" 8)}
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 1 )} 
wvScrollDown -win $_nWave1 5
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 1 2 3 4 5 6 7 8 9 10 11 12 13 \
           14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 )} 
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 1 2 3 4 5 6 7 8 9 10 11 12 13 \
           14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 )} 
wvSetRadix -win $_nWave1 -format Hex
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 1 )} 
wvSelectGroup -win $_nWave1 {REGISTER_FILE}
wvSelectSignal -win $_nWave1 {( "REGISTER_FILE" 1 )} 
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollDown -win $_nWave1 0
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 4
wvScrollUp -win $_nWave1 28
wvScrollUp -win $_nWave1 9
wvScrollUp -win $_nWave1 12
wvScrollUp -win $_nWave1 23
wvScrollUp -win $_nWave1 33
wvScrollUp -win $_nWave1 21
wvScrollUp -win $_nWave1 14
wvScrollUp -win $_nWave1 20
wvScrollUp -win $_nWave1 9
wvScrollDown -win $_nWave1 0
wvSelectGroup -win $_nWave1 {DUT}
wvZoom -win $_nWave1 0.000000 1643552.151714
wvZoom -win $_nWave1 0.000000 392006.968352
wvZoom -win $_nWave1 0.000000 63761.892008
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvZoomOut -win $_nWave1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 1
wvScrollUp -win $_nWave1 8
wvScrollDown -win $_nWave1 8
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollDown -win $_nWave1 1
wvScrollUp -win $_nWave1 23
wvScrollUp -win $_nWave1 2
wvSelectGroup -win $_nWave1 {DUT}
wvSelectGroup -win $_nWave1 {PC_COUNTER}
wvSelectGroup -win $_nWave1 {Control_unit}
wvSelectGroup -win $_nWave1 {imm_extends}
wvSelectGroup -win $_nWave1 {debug}
wvSelectGroup -win $_nWave1 {Control_unit}
wvSelectGroup -win $_nWave1 {debug}
wvSelectGroup -win $_nWave1 {DATA_PATH}
wvSelectGroup -win $_nWave1 {ALU}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {ALU}
wvSelectGroup -win $_nWave1 {ALU}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/CPU_IF}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_CONTROLLER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_CONTROLLER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_CONTROLLER}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_BUS}
wvSelectGroup -win $_nWave1 {REGISTER_FILE}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_BUS}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_BUS}
wvSelectGroup -win $_nWave1 {APB_REQUESTER/APB_RAM}
wvSelectGroup -win $_nWave1 {DATA_MEMORY}
wvResizeWindow -win $_nWave1 0 0 1699 898
wvSelectGroup -win $_nWave1 {summary}
wvZoom -win $_nWave1 173380.257771 325925.119759
wvZoomOut -win $_nWave1
wvSelectSignal -win $_nWave1 {( "summary/CPU" 6 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 7 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 4 )} 
wvSelectSignal -win $_nWave1 {( "summary/CPU" 5 )} 
wvSetCursor -win $_nWave1 283686.163389 -snap {("CPU" 5)}
wvSetCursor -win $_nWave1 205045.707462 -snap {("RAM" 3)}
wvSetCursor -win $_nWave1 261658.024474 -snap {("REGISTER_FILE" 0)}
wvExit
