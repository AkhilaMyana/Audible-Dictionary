import json
from difflib import get_close_matches
import pyttsx3

# Initialize TTS engine
engine = pyttsx3.init()

# Load dictionary data
data = json.load(open("data.json"))

def speak(text):
    """Function to speak text using pyttsx3"""
    engine.say(text)
    engine.runAndWait()

def translate(word):
    word = word.lower()
    if word in data:
        return data[word]

    elif word.title() in data:
        return data[word.title()]

    elif word.upper() in data:
        return data[word.upper()]

    elif len(get_close_matches(word, data.keys())) > 0:
        suggestion = get_close_matches(word, data.keys())[0]
        msg = f"Did you mean {suggestion} instead?"
        print(msg)
        speak(msg)

        decide = input("Press y for yes or n for no: \n")

        if decide == "y":
            msg = "Meaning for the word you entered is:"
            print(msg)
            speak(msg)
            return data[suggestion]

        elif decide == "n":
            msg = "Wrong choice..."
            print(msg + "\n")
            speak(msg)
            return msg

        else:
            msg = "You have entered wrong input, please enter just y or n"
            print(msg)
            speak(msg)
            return msg

    else:
        msg = "Wrong choice...Try for another word"
        print(msg)
        speak(msg)
        return msg


word = input("Enter the word you want to search:\n")
output = translate(word)

print(f"\nWord: {word}")
speak(f"The word entered is {word}")

if isinstance(output, list):
    print("Meaning(s):")
    speak("Meaning is")
    for item in output:
        print(item)
        speak(item)
else:
    print(output)
    speak(output)
