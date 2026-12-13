def read_text_file(file_name):
    with open(file_name, "r") as file:
        text = file.read()
    return text

def report_save(file_name, report_line):
    with open(file_name, "w") as file:
        for line in report_line:
            file.write(line + "\n")