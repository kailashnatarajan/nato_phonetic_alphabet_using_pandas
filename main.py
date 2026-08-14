import pandas as pd
name = input("Enter your name: ").upper()
data = pd.read_csv("nato_phonetic_alphabet.csv")
data_dict = {row['letter']: row['code'] for index,row in data.iterrows()}
data_list = [data_dict[letter] for letter in name if letter in data_dict]
print(data_list)
