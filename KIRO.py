import difflib
import random

slang_dict = {
    "Bindaas": "carefree or cool",
    "Fattu": "someone scared easily",
    "Timepass": "passing time casually",
    "Tapori": "street-smart person",
    "Jhakaas": "awesome or excellent"
}

fun_facts = [
    "Mumbai slang comes from a mix of Marathi, Hindi, and English!",
    "Many Bollywood movies use these words.",
    "Tapori culture is iconic in Mumbai street life."
]

print("Welcome to the Advanced Mumbai Slang Translator!")
sentence = input("Enter a sentence with slang words: ")

words = sentence.split()
translated = []

for word in words:
    key = next((k for k in slang_dict if k.lower() == word.lower()), None)
    if key:
        translated.append(slang_dict[key])
        print(f"Fun Fact: {random.choice(fun_facts)}")
    else:
        close_matches = difflib.get_close_matches(word, slang_dict.keys())
        if close_matches:
            translated.append(f"(unknown: did you mean '{close_matches[0]}'?)")
        else:
            translated.append(word)

print("\nTranslated sentence:")
print(" ".join(translated))
