# Nand2Tetris_HUJI
# Nand2Tetris — Building a Modern Computer From First Principles

![Course](https://img.shields.io/badge/Course-Nand2Tetris-blue)
![Hardware](https://img.shields.io/badge/Hardware-HDL%20%7C%20Hack%20Assembly-informational)
![Software](https://img.shields.io/badge/Software-VM%20%7C%20Compiler%20%7C%20Jack%20OS-success)

Complete implementations for the **From Nand to Tetris** curriculum—constructing a general-purpose computer system (`Hack`) from elementary logic gates up to a high-level object-based language (`Jack`) and operating system.

---

## Architecture Overview

The repository follows a bottom-up abstraction hierarchy divided into two main layers:

1. **Hardware Platform (Projects 0–5):** Designing logic gates, combinational/sequential circuits, an ALU, RAM hierarchy, a 16-bit CPU, and low-level machine language programs.
2. **Software Hierarchy (Projects 6–13):** Building a two-pass Assembler, a stack-based Virtual Machine translator, a two-tier Compiler (tokenizer, parser, and code generator), and a standard Operating System library.

---

## Projects Breakdown

### Part I: Hardware
| # | Project | Core Components & Deliverables | Status |
| :- | :--- | :--- | :---: |
| **0** | **Environment Setup** | Toolset familiarization and basic gate verification (`Not`, `Mux`) | ✅ |
| **1** | **Boolean Logic** | Elementary, 16-bit, and multi-way gates (`And`, `Or`, `Xor`, `Mux`, `DMux`, `Mux4Way16`, `DMux8Way`) | ✅ |
| **2** | **Boolean Arithmetic** | Combinational arithmetic chips (`HalfAdder`, `FullAdder`, `Add16`, `Inc16`, `ALU`) | ✅ |
| **3** | **Sequential Logic** | Memory hierarchy and registers (`Bit`, `Register`, `RAM8`–`RAM16K`, `PC`) | ✅ |
| **4** | **Machine Language** | Low-level Hack assembly programs (`Mult.asm`, `Fill.asm`) | ✅ |
| **5** | **Computer Architecture** | Full hardware integration (`Memory`, `CPU`, `Computer`) | ✅ |

### Part II: Software
| # | Project | Core Components & Deliverables | Status |
| :- | :--- | :--- | :---: |
| **6** | **Assembler** | Symbol resolution and translation from Hack Assembly to 16-bit binary code | ✅ |
| **7** | **VM I: Stack Arithmetic** | Stack arithmetic/logical operations and memory segment mapping | ✅ |
| **8** | **VM II: Program Control** | Branching (`label`, `goto`, `if-goto`) and function call/return stack frames | ✅ |
| **9** | **High-Level Language** | Interactive application built in the object-based **Jack** language | ✅ |
| **10** | **Compiler I: Syntax Analysis** | Lexical analyzer (Tokenizer) and recursive-descent parser generating XML | ✅ |
| **11** | **Compiler II: Code Generation** | Symbol tables, expression evaluation, control flow, and object compilation to VM code | ✅ |
| **12** | **Operating System** | Core Jack OS classes (`Math`, `String`, `Array`, `Output`, `Screen`, `Keyboard`, `Memory`, `Sys`) | ✅ |
| **13** | **Post-OS Extensions** | Custom system-level integrations and standalone Jack programs | ✅ |

---

## Technologies & Tools

* **Hardware Description:** Hack HDL (simulated via *Hardware Simulator*)
* **Low-Level Programming:** Hack Assembly Language (tested via *CPU Emulator*)
* **High-Level & System Software:** Jack Language, VM Language (*VM Emulator*, *Jack Compiler*)
* **Host Implementation Language:** `[Python / Java / C++]` *(update with the language used for Projects 6–11)*

---

## Testing & Verification

Each project directory contains `.tst` test scripts and `.cmp` compare files provided by the official Nand2Tetris software suite:

1. Launch the corresponding simulator (`HardwareSimulator`, `CPUEmulator`, or `VMEmulator`).
2. Load the target `.tst` script inside the project folder (`0`–`13`).
3. Run the script and verify `End of script - Comparison ended successfully`.

---

## Academic Integrity Notice

This repository is intended for portfolio and reference purposes. If you are currently enrolled in the Nand2Tetris course, please adhere to your institution's academic integrity guidelines and avoid copying solutions directly.
