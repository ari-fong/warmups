import random

b = "b"
c = "c"
d = "d"
f = "f"
g = "g"
h = "h"
j = "j"
k = "k"
l = "l"
m = "m"
n = "n"
p = "p"
q = "q"
r = "r"
s = "s"
t = "t"
v = "v"
w = "w"
x = "x"
y = "y"
z = "z"
ch = "ch"
gh = "gh"
sh = "sh"
th = "th"
wh = "wh"
zh = "zh"
blank = ""

#standard_vowels = {"a": 85, "e": 112, "i": 75, "o": 72, "u": 36}
#solo_vowels = {"ee", "ea": 47, "oo", "ou": 50}
#compound_vowels = ["w", "y", "i", "u"]
# ae ao ei eu iu
# ai ea ee ey ie oa oe oi oo ou ow ua ue ui 
vowel_frequencies = {
        "a":    6756,
        "a*":   1124,
        "ai":   223,
        "ail":  0,
        "air":  46,
        "al":   165,
        "ar":   871,
        "ar*":  31,
        "are":  50,
        "au":   146,
        "augh": 12,
        "aw":   75,
        "ay":   131,
        "e":    5860,
        "e*":   242,
        "ea":   406,
        "ea*":  30,
        "ear":  60,
        "ee":   249,
        "ei":   41,
        "eigh": 18,
        "eo":   10,
        "er":   1979,
        "er*":  41,
        "ere":  31,
        "eu":   28,
        "ew":   60,
        "ey":   54,
        "i":    7285,
        "i*":   938,
        "ie":   110,
        "ie*":  23,
        "igh":  88,
        "ir":   104,
        "o":    5446,
        "o*":   466,
        "oa":   126,
        "oe":   13,
        "oi":   92,
        "oo":   287,
        "oo*":  24,
        "or":   633,
        "ou":   651,
        "ou*":  10,
        "ough": 15,
        "our":  21,
        "ow":   243,
        "oy":   48,
        "u":    2616,
        "u*":   347,
        "ua":   0,
        "ue":   27,
        "ui":   16,
        "ur":   234,
        "uy":   0,
        "y":    2135,
        "y*":   23,
}



def vowel():
    silent_e = False
    vowel = choose_dict(vowel_frequencies)
    if vowel[-1] == "*":
        silent_e = True
        vowel = vowel[:-1]
    return vowel, silent_e


glides = ["l", "r"]
nasals = ["n", "m"]
stops = [["d", "b", "g"], ["t", "p", "k"]]
fricatives = [["z", "th", "v", "zh"], ["f", "th", "s", "sh", "h"]]
affricates = [["j"], ["ch"]]
special_fricatives = [[""], ["s"]]
special_stops = [["d"], ["t"]]

# grand
# cramp
# pulp
# helm
# bilk
# self

# f n
# g n
# f g
# f s
# a


def choose_dict(letter_dict):
    letter = random.choices(list(letter_dict.keys()), weights=list(letter_dict.values()), k=1)
    return letter[0]



def choose(letter_list):
    return random.choice(letter_list)


def maybe_choose(letter_list, complexity):
    if random.random() < complexity:
        return choose(letter_list)
    return ""


def compound_vowel(complexity):
    is_solo = random.random() > complexity
    if is_solo:
        possible_vowels = []
        possible_vowels.extend(standard_vowels)
        possible_vowels.extend(solo_vowels)
        return choose(possible_vowels)
    standard_vowel = choose(standard_vowels)
    vowel_modifiers = [vowel for vowel in compound_vowels if vowel != standard_vowel]
    compound_vowel = ""
    compound_vowel += maybe_choose(vowel_modifiers, complexity)
    compound_vowel += standard_vowel
    compound_vowel += maybe_choose(vowel_modifiers, complexity)
    return compound_vowel


def compound_consonant_prefix(complexity):
    # grown, glow - s g
    # flow, frown - f g
    # spin, skid - sf s
    # snake, smack - sf n
    # splendor - sf s g
    # otherwise only n alone
    consonant = ""
    voiced = 0 if random.random() < 0.5 else 1

    primary_consonant_type = choose(["stop", "fricative", "affricate", "nasal", "glide"])
    if voiced and primary_consonant_type == "stop" or primary_consonant_type == "nasal":
        consonant += maybe_choose(special_fricatives[voiced], complexity)

    if primary_consonant_type == "stop":
        consonant += choose(stops[voiced])
    elif primary_consonant_type == "fricative":
        consonant += choose(fricatives[voiced])
    elif primary_consonant_type == "affricate":
        consonant += choose(affricates[voiced])
    elif primary_consonant_type == "nasal":
        consonant += choose(nasals)
    elif primary_consonant_type == "glide":
        consonant += choose(glides)

    if primary_consonant_type == "stop" or primary_consonant_type == "fricative":
        consonant += maybe_choose(glides, complexity)

    return consonant


def compound_consonant_suffix(complexity):
    consonant = ""
    consonant += maybe_choose(glides, complexity)
    consonant += maybe_choose(nasals, complexity)
    voiced = 0 if random.random() < 0.5 else 1
    consonant_list = choose([stops, fricatives, affricates])
    consonant += maybe_choose(consonant_list[voiced], complexity)
    consonant += maybe_choose(special_stops[voiced], complexity)
    consonant += maybe_choose(special_fricatives[voiced], complexity)
    return consonant


def compound_syllable(syllable_complexity, consonant_complexity, vowel_complexity):
    has_prefix = random.random() < syllable_complexity
    has_suffix = random.random() < syllable_complexity
    syllable = ""
    if has_prefix:
        syllable += compound_consonant_prefix(consonant_complexity)
    syllable += compound_vowel(vowel_complexity)
    if has_suffix:
        syllable += compound_consonant_suffix(consonant_complexity)
    return syllable


def word(word_complexity, word_complexity_dropoff, syllable_complexity, consonant_complexity, vowel_complexity):
    word = compound_syllable(syllable_complexity, consonant_complexity, vowel_complexity)
    word_complexity -= word_complexity_dropoff
    while random.random() < word_complexity:
        word += compound_syllable(syllable_complexity, consonant_complexity, vowel_complexity)
        word_complexity -= word_complexity_dropoff
    return word

for i in range(20):
    print(vowel())
#for i in range(20):
#    print(word(0.6, 0.1, 0.7, 0.3, 0.3))
