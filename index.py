def compact_archive(input_file, output_file):
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    result = []
    inside_string = False

    for char in content:
        if char == '"':
            inside_string = not inside_string
            result.append(char)
        else:
            if inside_string:
                # inside the string: keeps everything (including spaces)
                result.append(char)
            else:
                # outside the string: remove spaces, tabs, newlines and carriage returns
                if char not in [" ", "\t", "\n", "\r"]:
                    result.append(char)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("".join(result))


# usage example:
compact_archive("archive.txt", "compacted_archive.txt")
