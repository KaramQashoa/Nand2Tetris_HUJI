// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Mult.asm

// Multiplies R0 and R1 and stores the result in R2.
// (R0, R1, R2 refer to RAM[0], RAM[1], and RAM[2], respectively.)
// The algorithm is based on repetitive addition.

//// Replace this comment with your code.

//R2 <- 0
@R2
M = 0

//num <- R1, val <- R0
@R1
D = M
@num
M = D

@R0
D = M
@val
M = D

//if(R0 >= R1) goto LOOP
@R0
D = M
@R1
D = D - M
@LOOP
D;JGE

//if(R1 > R0) num <- R0, val <- R1
@R0
D = M
@num
M = D

@R1
D = M
@val
M = D

(LOOP)

//if(num == 0) goto END
@num
D = M
@END
D;JEQ

//R2 = R2 + val
@val
D = M
@R2
M = M + D

//num = num - 1
@num
M = M - 1

//goto LOOP
@LOOP
0;JMP

(END)
@END
0;JMP
