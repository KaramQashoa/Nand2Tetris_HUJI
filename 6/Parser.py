

class Parser:
    def __init__(self, file_path):
        self.file_path = file_path
        self.commands = []
        self.current_command_index = -1

        with open(file_path, "r") as file:
            row_lines = file.readlines()

            for line in row_lines:
                line = line.split('//')[0].strip()
                if line != '':
                    self.commands.append(line)

    def hasMoreLines(self):
        if self.current_command_index < len(self.commands) - 1:
            return True
        return False

    def advance(self):
        self.current_command_index += 1

    def instructionType(self):
        current_command = self.commands[self.current_command_index]

        if current_command.startswith('@'):
            return "A_INSTRUCTION"
        elif current_command.startswith('('):
            return "L_INSTRUCTION"
        else:
            return "C_INSTRUCTION"

    def symbol(self):
        current_command = self.commands[self.current_command_index]

        if current_command.startswith('@'):
            return current_command[1:]
        elif current_command.startswith('('):
            return current_command[1:-1]
        return ""
    def dest(self):
        current_command = self.commands[self.current_command_index]

        if '=' in current_command:
            return current_command.split('=')[0]
        else:
            return "null"

    def comp(self):
        current_command = self.commands[self.current_command_index]

        if '=' in current_command:
            result = current_command.split('=')[1]

            if ';' in result:
                return result.split(';')[0]
            return result

        elif ';' in current_command:
            return current_command.split(';')[0]

        return ""


    def jump(self):
        current_command = self.commands[self.current_command_index]

        if ';' in current_command:
            return current_command.split(';')[1]
        return "null"


if __name__ == "__main__":
    parser = Parser("test.asm")