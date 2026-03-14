import pandas as pd
from googletrans import Translator
import asyncio

async def main():
    # Read the CSV file containing English words
    # Make sure you have a file named 'english.csv' in the same directory
    data = pd.read_csv("english.csv")
    print("--- Original Data ---")
    print(data)

    translator = Translator()
    translations = {}

    # Iterate through all columns and translate unique elements
    for column in data.columns:
        unique = data[column].unique()
        for element in unique:
            # We specify dest='vi' to translate into Vietnamese
            # 'src' can be generally omitted or set to 'en'
            translated = await translator.translate(element, dest='vi')
            translations[element] = translated.text

    print("\n--- Translations Dictionary ---")
    for item in translations.items():
        print(item)

    # Replace the English words with Vietnamese in the dataframe
    data.replace(translations, inplace=True)

    print("\n--- Translated Data ---")
    print(data)

if __name__ == "__main__":
    asyncio.run(main())
