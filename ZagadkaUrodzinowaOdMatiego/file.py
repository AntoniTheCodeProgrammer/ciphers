# SZACHOWNICA POLIBIUSZA(ang. Polybius Square)

# FUNKCJE:

def dict_creator(green_word, pink_word, key):
    dictionary = {}
    index = 0
    for i in range(5):
        for j in range(5):
            key_dict = green_word[j] + pink_word[i]
            dictionary[key_dict] = key[index]
            index += 1
    return dictionary

def solver(key, word):
    result = ""
    for char in word:
        if char in key.keys():
            result += key[char]
        else:
            return f"Character ({char}) not in dictionary"
    return result

# DANE:
green_words = ["PATYK"]
pink_word = "BAŃKI"
keys = ["KOMPUTER_________________",
        "KOMPUTERABCDFGHIJLNSVWXYZ"]
word = ["KK", "PA", "YA", "TA", "YI", "AK", "AA", "KK", "PA", "AA", "KK"]

for green_word in green_words:
    for key in keys:
        key_dictionary = dict_creator(green_word, pink_word, key)
        print("DATA:")
        print(green_word)
        print(pink_word)
        print(key)
        print()

        print("Wynik: " + solver(key_dictionary, word))
        print()

