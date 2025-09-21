# A light AI-ish interpreter for natural language commands
# Not full NLP, just keyword-based for hackathon demo

import re

def interpret_nl_command(user_input):
    user_input = user_input.lower()

    if "create" in user_input and "folder" in user_input:
        match = re.search(r"called (\w+)", user_input)
        if match:
            return ("mkdir", [match.group(1)])

    if "list files" in user_input or "show files" in user_input:
        return ("ls", [])

    if "current directory" in user_input:
        return ("pwd", [])

    if "delete" in user_input:
        match = re.search(r"delete (.+)", user_input)
        if match:
            return ("rm", [match.group(1)])

    return None
