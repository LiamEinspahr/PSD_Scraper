from globals.global_paths import STATIC_TEXT_HANDLER_DIR


# find and read a text file via file name
def read_static_text(file_name: str) -> list[str]:

    build_file_content: list[str] = []

    try:
        with open(STATIC_TEXT_HANDLER_DIR / file_name, "r", encoding="utf-8") as file:
            for line in file:
                build_file_content.append(line)
                print(f"READ CONTENT: {line}")

    except FileNotFoundError:
        print("File not found...")

    except PermissionError:
        print("You do not have permisesion to read that file...")

    return_content = build_file_content
    return(return_content)


# format the static text into a single string with newline breaks
def format_static_text(file_content: list[str]) -> str:

    build_formatted_string: str = ""

    for index, content in enumerate(file_content):

        line = content.rstrip("\n")

        if index != len(file_content)-1:
            build_formatted_string += line + "\n"
        else:
            build_formatted_string += line

    returnContent = build_formatted_string
    return(returnContent)

def process_static_text(file_name: str, format: bool) -> str | list[str]:

    initial_file_content: list[str] = []
    build_formatted_string = ""
    return_content: any # will end up as str or list[str]

    try:
        initial_file_content = read_static_text(file_name)
    except Exception as e:
        print(f"Could not read the file: {e}")

    
    if format:
        try:
            build_formatted_string = format_static_text(initial_file_content)
        except Exception as e:
            print(f"Could not format the file content: {e}")

        return_content = build_formatted_string
        return(return_content) # return type: str
    
    else:
        return_content = initial_file_content
        return(return_content) # return type: list[str]
