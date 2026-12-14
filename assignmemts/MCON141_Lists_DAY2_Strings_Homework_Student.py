# %%
# # MCON 141 — Lists and Strings — Homework
#
# Complete only one format (.ipynb or .py). Use functions and previously taught Python constructs. No dictionaries, sets, comprehensions, lambda, regular expressions, recursion or new libraries. Use Pyzo or IDLE for required debugging. Submit your own work.
#
# Target: 120 minutes. Total: 100 points.
#
# Name: Libby Baker

# %%
# ## 1. The Guest List — 10 points / 10 min
#
# Write a function returning a new list of names with leading/trailing spaces removed and lowercase letters. Preserve order and duplicates; do not mutate the original. Print both lists and verify distinct identities using id(). Expected: ["sarah", "rachel", "leah", "rachel", "sarah", "esther"].

guests = ["  SARAH ", "Rachel", " leah ", "RACHEL ", " Sarah", "Esther"]

# Write your solution, explanation (where required), and tests here.

def format_guests(og_guests):
    new_guests = []
    for guest in og_guests:
        guest = guest.strip().lower()
        new_guests.append(guest)
    return new_guests

guest_list = format_guests(guests)
print(guests)
print(guest_list)
print(f"ID Guests: {hex(id(guests))}; ID Guestlist: {hex(id(guest_list))}")
# %%
# ## 2. The Hidden Message — 15 points / 15 min
#
# Write a function returning an uppercase string made from the first character of each nonempty word. Ignore empty strings; do not mutate the original list. Expected: BELIEVE. Test at least three lists including an empty list.

words = ["bright", "eagle", "lantern", "island", "evening", "valley", "emerald"]
words1 = ['Candy', 'hand', 'intern', 'Child', 'Klatch', '', 'entity', 'nah']
words2 = []
# Write your solution, explanation (where required), and tests here.
def get_acronym(word_list):
    acronym_list = []
    for word in word_list:
        word = word.strip()
        if word != "":
            letter = word[0]
            acronym_list.append(letter)
    acronym = "".join(acronym_list).upper()
    return acronym

print(get_acronym(words))
print(get_acronym(words1))
print(get_acronym(words2))


# %%
# ## 3. The Search Engine — 15 points / 20 min
#
# Write a function accepting titles and a search term. Return a new list of titles containing the term, case-insensitively. Preserve original capitalization and order; do not mutate the original. Return an empty list if no matches. Test multiple, one and zero matches. For GARDEN expect The Secret Garden, A Garden of Stars, The Midnight Garden.

titles = ["The Secret Garden", "Python Programming", "A Garden of Stars", "Learning Python", "The Midnight Garden"]
term = "GARDEN"

# Write your solution, explanation (where required), and tests here.
def search_engine(titles, term):
    matches = []
    for title in titles:
        if term.lower() in title.lower():
            matches.append(title)
    return matches

print(search_engine(titles, term))
# %%
# ## 4. The Vocabulary Investigator — 20 points / 25 min
#
# Write a function accepting a sentence and returning lowercase words appearing exactly once, in original order. Compare case-insensitively; spaces separate words. Exclude all occurrences of repeated words. No dictionaries or sets. Expected: ["hope", "and", "joy"]. Test all unique, all repeated, mixed capitalization and empty string.

sentence = "Hope brings light and light brings joy"

# Write your solution, explanation (where required), and tests here.
def knock_repeats(sentence):
    sentence_list = sentence.lower().split()
    final_list = []
    for word in sentence_list:
        tester = sentence_list.copy() # creates a fresh copy of the list for every word to be tested
        tester.remove(word)
        if not(word in tester):
            final_list.append(word)
    return final_list

print('1.', knock_repeats(sentence))
print('2. ', knock_repeats('My bonnie lies over the Ocean, My Bonnie lies over the sea'))
print('3.',knock_repeats('And miles to go before I sleep and miles to go before I sleep'))
print('4.', knock_repeats(''))
print('5.', knock_repeats("Have yourselves a Happy Chanukah"))
# %%
# ## 5. The Mysterious Guest List — 15 points / 20 min
#
# The code should return cleaned names without mutating the original. Debug in Pyzo or IDLE: set a breakpoint inside the function, step through, observe both lists and their IDs, identify the responsible statement, explain the unexpected mutation, repair it, and write assertions verifying contents and distinct identities. Include a brief debugging explanation.

def clean_guests(guests):
    cleaned = guests.copy()
    for i in range(len(cleaned)):
        cleaned[i] = cleaned[i].strip().lower()
    return cleaned

original = ["  SARAH", "Rachel  ", " LEAH "]
result = clean_guests(original)
print(original)
print(result)
print(id(original))
print(id(result))

assert id(original) != id(result), "Something went wrong"
assert original == ["  SARAH", "Rachel  ", " LEAH "], "Wrong"
assert result == ["sarah", "rachel", 'leah'], "Also wrong"
print("All clear")

# Write your solution, explanation (where required), and tests here.
# Here, variable 'cleaned' points to the original list. So anything that is done to cleaned mutates the original list. One needs to create a new list to work with.

# %%
# ## 6. The Word Pattern Investigator — 25 points / 30 min
#
# A palindrome reads the same forward and backward. Write a function returning a new list of palindromes, comparing case-insensitively while preserving original capitalization and order. Ignore empty strings; do not mutate the original. Construct the reversed word using a loop and string operations; no reversed() or reverse slicing. Expected: ["level", "radar", "civic", "Anna"]. Test odd/even lengths, single characters, empty strings, no matches and empty list.

words = ["level", "garden", "radar", "python", "civic", "Anna", "moon"]

# Write your solution, explanation (where required), and tests here.
def find_palindrome(words):
    palindromes = []
    for word in words:
        if word.strip() != '':
            accum = len(word) - 1
            backward = ''
            while accum > -1:
                backward =  backward + word[accum]
                accum -= 1
            if backward.lower() == word.lower():
                palindromes.append(word)
    return palindromes

print(find_palindrome(words))
print(find_palindrome(['', 'lamb', 'kayak', '  ', 'cookies', "ewe", '']))

