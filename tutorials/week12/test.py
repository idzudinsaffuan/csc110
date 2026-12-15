from dataclasses import dataclass
from datetime import date

pet_data = [ ['Kyoko', 'cat', 14], ['Chirly', 'bird', 4], ['Bumbly', 'dog', 5], ['Pocoyo', 'cat', 3], ['Tomoyo', 'cat', 3], ['Mia', 'dog', 2] ]

def is_senior(cur_pets: list[list], pet_name: str)-> bool:
    """Return whether the pet with the given pet_name is a senior pet (at least 8 years old).
    The list cur_pets is structured in the same way as in the example pet_data provided at the start of this question.

    Preconditions:
    - All pet names in cur_pets are unique
    - pet_name exists as a pet's name in cur_pets
    >>> is_senior(pet_data, 'Kyoko')
    True
    >>> is_senior([['Luna', 'cat', 9], ['Belgirl', 'cat', 3]], 'Belgirl')
    False
    """
    # Note: You must use comprehensions below. Loops are not allowed.
    senior = [pet[0] for pet in cur_pets if pet[2] >= 8]
    return pet_name in senior

def get_species(cur_pets: list[list])-> set[str]:
    """Return a set of all the species in the given cur_pets list of lists.
    The list cur_pets is structured in the same way as in the example pet_data provided at the start of this question.
    >>> get_species(pet_data) == {'cat', 'dog', 'bird'}
    True
    >>> one_pet = [['Bonny', 'dog', 3]]
    >>> get_species(one_pet)
    {'dog'}
    """
    # Note: You must use comprehensions below. Loops are not allowed. # Complete the function body below according to the docstring.
    return {pet[1] for pet in cur_pets}

def all_dogs_and_some_senior(cur_pets: list[list])-> bool:
    """Return whether all pets in cur_pets are of the species 'dog' and at least one of them is a senior pet (at least 8 years old).
    >>> some_pets = [['Aisha', 'dog', 16], ['Murphy', 'dog', 4]]
    >>> all_dogs_and_some_senior(some_pets)
    True
    """
    # Note: You must use any() and/or all(), and one or more of the functions from Part (a) # and/or Part (b) as a helper. Loops are not allowed.
    names = [x[0] for x in cur_pets]
    if get_species(cur_pets) == {'dog'}:
        return any([is_senior(cur_pets, y) for y in names])
    else:
        return False

def new_pets_needed(cur_pets: list[list], ideal_pet_counts: dict[str, int])-> dict[str, int]:
    """Return a new dictionary that maps each species from ideal_pet_counts to the number of new pets of that species that are needed to reach the ideal count.
    If the current number of that species owned is already greater than or equal to the ideal number,
    the number of new pets of that species that are needed should be 0.
    The list cur_pets is structured in the same way as in the example pet_data,
    and includes information about each pet a person already has.
    The dict ideal_pet_counts is a dictionary that maps species to the ideal number of pets of that species that the person wants to have.
    Preconditions:
    - all([ideal_pet_counts[species] >= 0 for species in ideal_pet_counts])
    >>> res = new_pets_needed(pet_data, {'cat': 10, 'tarantula': 0, 'dog': 1})
    >>> res == {'cat': 7, 'tarantula': 0, 'dog': 0}
    True
    """
    current_dict = {}
    for i in cur_pets:
        if i[1] not in current_dict:
            current_dict[i[1]] = 1
        else:
            current_dict[i[1]] += 1

    for j in ideal_pet_counts:
        if j not in current_dict:
            current_dict[j] = ideal_pet_counts[j]

    after = {}

    for k in ideal_pet_counts:
        after[k] = ideal_pet_counts[k] - current_dict[k]

    for l in after:
        if after[l] <= 0:
            after[l] = 0

    return after


def increment_ages(cur_pets: list[list]) -> None:
    """Increment the age of all pets in cur_pets list of lists by one.
    The list cur_pets is structured in the same way as in the example pet_data
    provided at the start of this question.
    >>> two_pets = [['Luna','cat', 1], ['Lulu', 'cat', 3]]
    >>> increment_ages(two_pets)
    >>> two_pets
    [['Luna', 'cat', 2], ['Lulu', 'cat', 4]]
    """
    for i in range(len(cur_pets)):
        cur_pets[i][2] = cur_pets[i][2] + 1

def test_increment_ages() -> None:
    """Test that increment_ages mutates the list it is given correctly.
    """
    lst = [['Luna', 'cat', 1]]
    increment_ages(lst)
    assert lst == [['Luna', 'cat', 2]]

@dataclass
class Pet:
    name: str
    species : str
    birthdate: date

def get_age(p: Pet, today: date) -> int:
    """Return how old p is in years, based on today's date.
    >>> cat = Pet('Pudding', 'cat', date(2020, 11, 2))
    >>> get_age(cat, date(2023, 12, 15))
    3
    >>> dog = Pet('Miracle', 'dog', date(2022, 12, 25))
    >>> get_age(dog, date(2023, 12, 15))
    0
    >>> turtle = Pet('Qiqi', 'turtle', date(2027, 12, 25))
    >>> get_age(turtle, date(2022, 12, 15))
    0
    """
    d = p.birthdate
    years = today.year - d.year
    if d.month > today.month or (d.month == today.month and d.day > today.day):
        if d.year < today.year:
            years -= 1
        else:
            return 0
    return years

[2,]
if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
