call C:\Xilinx\Vivado\2020.2\bin\xvlog.bat --sv rv32i_pkg.sv DATA_MEMORY.sv dmem_b.sv tb_mem.sv
call C:\Xilinx\Vivado\2020.2\bin\xelab.bat tb_mem -s m1
call C:\Xilinx\Vivado\2020.2\bin\xsim.bat m1 -R
