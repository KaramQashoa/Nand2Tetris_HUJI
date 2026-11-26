// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Fill.asm

// Runs an infinite loop that listens to the keyboard input. 
// When a key is pressed (any key), the program blackens the screen,
// i.e. writes "black" in every pixel. When no key is pressed, 
// the screen should be cleared.

//// Replace this comment with your code.

(LOOP)

//TopPixle <- 16384 (screen),BottomPixel <- 24575, bwp <- 0 (white pixel)
@16384
D = A
@TopPixel
M = D

@24575
D = A
@BottomPixel
M = D

@bwp
M = 0

//if(@KBD == 0) goto(LOOPSCREEN)
@KBD
D = M
@LOOPSCREEN
D;JEQ

//bwp <- -1
@bwp
M = -1

(LOOPSCREEN)

//if(TopPixel > BottomPixel) goto(LOOP)
@BottomPixel
D = M
@TopPixel
D = D - M
@LOOP
D;JLT

//RAM[TopPixel] <- bwp
@bwp
D = M
@TopPixel
A = M
M = D

//RAM[BottomPixel] <- bwp
@bwp
D = M
@BottomPixel
A = M
M = D

//TopPixel <- TopPixel +1
@TopPixel
M = M + 1

//BottomPixel <- BottomPixel -1
@BottomPixel
M = M - 1

//goto(LOOPSCREEN)
@LOOPSCREEN
0;JMP

