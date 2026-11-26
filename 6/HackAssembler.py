import sys
from Parser import Parser
from Code import Code
from SymbolTable import SymbolTable


def main():
    input_file = sys.argv[1]
    output_file = input_file.replace('.asm', '.hack')

    ## first pass
    parser = Parser(input_file)
    symbol_table = SymbolTable()

    symbol_table.addEntry('SP', 0)
    symbol_table.addEntry('LCL', 1)
    symbol_table.addEntry('ARG', 2)
    symbol_table.addEntry('THIS', 3)
    symbol_table.addEntry('THAT', 4)
    symbol_table.addEntry('SCREEN', 16384)
    symbol_table.addEntry('KBD', 24576)

    for i in range(16):
        symbol_table.addEntry(f"R{i}", i)

    rom_address = 0
    while parser.hasMoreLines():
        parser.advance()
        if parser.instructionType() == "L_INSTRUCTION":
            symbol_table.addEntry(parser.symbol(), rom_address)
        else:
            rom_address += 1

    ## second pass
    parser = Parser(input_file)
    code = Code()
    ram_address = 16

    with open(output_file, 'w') as out:
        while parser.hasMoreLines():
            parser.advance()
            inst_type = parser.instructionType()

            if inst_type == "A_INSTRUCTION":
                symbol = parser.symbol()
                if symbol.isdigit():
                    address = int(symbol)
                else:
                    if not symbol_table.contains(symbol):
                        symbol_table.addEntry(symbol, ram_address)
                        ram_address += 1
                    address = symbol_table.getAddress(symbol)
                out.write(f"0{address:015b}\n")
            elif inst_type == "C_INSTRUCTION":
                c_bits = code.comp(parser.comp())
                d_bits = code.dest(parser.dest())
                j_bits = code.jump(parser.jump())
                out.write(f"111{c_bits}{d_bits}{j_bits}\n")

if __name__ == "__main__":
    main()