def parse_mcq_output(raw_output: str) -> int:

    if not raw_output:
        return -1

    text = raw_output.strip().upper()
    first_char = text[0]

    if first_char == "A":
        return 0
    elif first_char == "B":
        return 1
    elif first_char == "C":
        return 2

    tokens = text.split()

    for token in tokens:
        if token == "A":
            return 0
        elif token == "B":
            return 1
        elif token == "C":
            return 2

    return -1