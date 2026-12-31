import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    print("API key missing in the .env file")
    exit(1)

client = Anthropic(api_key=api_key)
MODEL = "claude-haiku-4-5"


def ask_claude(user_text, instruction):
    prompt = f"""
    You are a text processing assistant.
    
    Here is the user's text:
    
    --- START OF TEXT ---
    {user_text}
    --- END OF TEXT ---
    
    The user wants:
    {instruction}
    
    Now perform the instruction based on the provided text.
    """

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text


def main():
    print("\n=======================")
    print("ADVANCED TEXT PROCESSOR (EOF MODE)")
    print("=========================")

    print("Paste your full content below.")
    print("--- After pasting, press:")
    print("     Windows: CTRL + Z then Enter")
    print("     Mac/Linux: Ctrl + D")
    print("\nPaste now:\n")

    # MULTILINE INPUT USING EOF
    try:
        user_text = ""
        while True:
            line = input()
            user_text += line + "\n"
    except EOFError:
        pass  # user finished input

    print("\nContent received!")
    print("Now tell me what you want to do with it. \n")

    while True:
        instruction = input("Your instruction (or type 'exit' to stop): ")

        if instruction.lower() in ["exit", "quit"]:
            print("\nGoodbye")
            break

        print("\nProcessing---\n")
        result = ask_claude(user_text, instruction)

        print("Result:\n")
        print(result)
        print("\n----------------------\n")


if __name__ == "__main__":
    main()
