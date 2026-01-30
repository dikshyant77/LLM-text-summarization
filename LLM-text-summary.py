from transformers import pipeline
from colorama import Fore, Style, init

init(autoreset=True)

DEFAULT_MODEL = "google/pegasus-xsum"

def summarize_text(text, min_length, max_length, model_name=DEFAULT_MODEL):
    print(Fore.BLUE + Style.BRIGHT + f"\n Performing AI summarization using Model: {model_name}")
    summarizer = pipeline("summarization", model=model_name)
    result = summarizer(text, min_length = min_length, max_length = max_length)
    return result[0]["summary_text"]

if __name__ == "__main__":
    print(Fore.YELLOW + Style.BRIGHT + "\n Hi there! what's your name? ")
    user_name = input("Your name! ").strip() or "User"
    print(Fore.GREEN + f"Welcome, {user_name}! Let's give your text you want to summarize: ")
    print(Fore.YELLOW + Style.BRIGHT + "\n Please enter the text you want to summarize : ")
    user_text = input("> ").strip()

    if not user_text:
        print(Fore.RED+ "No text provided. Exiting. ")
    else: 
        print(Fore.YELLOW +"Enter the model name you want to use (e.g., facebook/bart-large-cnn):")
    model_choice = input("Model name (leave blank for default): ").strip() or DEFAULT_MODEL

    print(Fore.YELLOW + "\nChoose yuor summarization style")
    print("1. Standard (Quick & concise)")
    print("2. Enchanced Summary (More detailed and refined)")
    style_choice = input("Enter 1 or 2: ").strip()

    if style_choice == "2":
        min_length, max_length = 80,200
        print(Fore.BLUE + "Enhancing summarization process...")
    else:
        min_length, max_length = 50,150
        print(Fore.BLUE + "Using standard summarization settings...")
    try:
        summary = summarize_text(user_text, min_length, max_length, model_name = model_choice)
        print(Fore.GREEN+ Style.BRIGHT + f"\n AI Summarizer Output fro {user_name}:")
        print(Fore.GREEN + summary)
    except Exception as e:
        print(Fore.RED + f"Failed to genrate summary. Error: {e}")
