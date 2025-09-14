# Audible-Dictionary
# Pre-requisites
- Python 3.7+ 
- pyttsx3 library 
- data.json file containing dictionary words and meanings

# 📖 Talking Dictionary App

A Python dictionary application that allows you to:
- Search words and get their **meanings** from a JSON file.
- Get **suggestions** if you misspell a word.
- Hear the **word and its meaning(s)** using **Text-to-Speech (TTS)**.

---

## 🚀 Features
- Lookup words in a dictionary (`data.json`).
- Handles different cases (`word`, `Word`, `WORD`).
- Suggests closest matches if the word is misspelled.
- Interactive prompts (`y/n`) to confirm suggestions.
- **Text-to-Speech (pyttsx3)** integration:
  - Reads the word entered.
  - Reads all meanings aloud.
  - Speaks error messages too.

---

# Usage
- Run the script with common : python Dictionary.py
