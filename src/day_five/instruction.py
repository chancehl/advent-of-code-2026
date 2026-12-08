import re
from enum import Enum


class InstructionType(Enum):
    APPEND = 1
    MULTIPLY = 2
    DIVIDE = 3
    REPLACE_ALL = 4
    OCTAL = 5
    BACKSPACE = 6


class Instruction:
    type: InstructionType
    operands: tuple[int | None, int | None]

    def __init__(self, raw: str) -> None:
        type, operands = self._parse_instruction(raw)
        self.type = type
        self.operands = operands

    def __repr__(self) -> str:
        match self.type:
            case InstructionType.OCTAL:
                return "OCT"
            case InstructionType.BACKSPACE:
                return "BKSP"
            case InstructionType.REPLACE_ALL:
                return f"REPL {self.operands[0]} -> {self.operands[1]}"
            case InstructionType.MULTIPLY:
                return f"MULT {self.operands[0]}"
            case InstructionType.DIVIDE:
                return f"DIV {self.operands[0]}"
            case InstructionType.APPEND:
                return f"APPEND {self.operands[0]}"

    def _parse_instruction(
        self, raw: str
    ) -> tuple[InstructionType, tuple[int | None, int | None]]:
        bracketless = re.sub(r"[\[\]]", "", raw)

        if re.search(r"^\d+$", bracketless):
            return (InstructionType.APPEND, (int(bracketless), None))
        elif re.search(r"\*\d+", raw):
            return (
                InstructionType.MULTIPLY,
                (int(re.sub(r"\*", "", bracketless)), None),
            )
        elif re.search(r"\/\d+", raw):
            return (InstructionType.DIVIDE, (int(re.sub(r"\/", "", bracketless)), None))
        elif re.search(r"\d+\->\d+", raw):
            operands = re.sub(r"\->", " ", bracketless).split(" ")
            return (InstructionType.REPLACE_ALL, (int(operands[0]), int(operands[1])))
        elif bracketless == "oct":
            return (InstructionType.OCTAL, (None, None))
        elif bracketless == "bksp":
            return (InstructionType.BACKSPACE, (None, None))
        else:
            raise ValueError(f"Invalid instruction: {raw}")
