from functools import reduce
import random

prefixes = ['Mystic', 'Golden', 'Dark', 'Shadow', 'Silver']
suffixes = ['storm', 'song', 'fire', 'blade', 'whisper']

def create_fantasy_name(list_1, list_2):
  return random.choice(list_1) + ' ' + random.choice(list_2)

#Under the suffixes list, define a capitalize_suffix() function that returns a capitalized name parameter. 
# Then, use the map() function to apply capitalize_suffix() to each item in the suffix list and store in a variable.
def capitalize_suffix(name):
    return name.capitalize()

capital_suffix = list(map(capitalize_suffix, suffixes))


random_names = [create_fantasy_name(prefixes, capital_suffix) for _ in range(10)]
print(random_names)

def fire_in_name(name):
   return 'Fire' in name

def concatenate_names(name1, name2):
   return name1 + name2

fire_in_random = list(filter(fire_in_name, random_names))

concatenate_result = reduce(concatenate_names, fire_in_random, '')

def display_name_info():
    for n in random_names:
      print(n)
    print(fire_in_random)
    print(concatenate_result)
display_name_info()