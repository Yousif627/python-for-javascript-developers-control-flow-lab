#Exercise 1
def check_letter():
    letter = input("Enter a letter (a-z or A-Z): ").lower()
    vowels = "a,e,i,o,u"
    if letter in vowels:
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

check_letter()

#Exercise 2
def check_voting_eligibility():
        voting_age = 18
        age_input = input("Please enter your age: ")
        age = int(age_input)
        if age < 0:
            print("Age cannot be negative.")
            return
        if age >= voting_age:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote.")

check_voting_eligibility()

#Exercise 3 

def calculate_dog_years():
        age_input = input("Input a dog's age: ")
        age = int(age_input)
        if age == 0:
            dog_years = 0
        elif age == 1:
            dog_years = 10
        elif age == 2:
            dog_years = 20
        else:
            dog_years = 20 + (age-2) * 7
        print(f"The dog's age in dog years is {dog_years}.")
calculate_dog_years()

#Exercise 4

def weather_advice():
    cold = input("Is it cold? (yes/no): ").lower()
    raining = input("Is it raining? (yes/no): ").lower()

    is_cold = cold == "yes"
    is_raining = raining == "yes"

    if is_cold and is_raining:
        print("Wear a waterproof coat.")
    elif is_cold and not is_raining:
        print("Wear a warm coat.")
    elif not is_cold and is_raining:
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")


weather_advice()


#Exercise 5

def fizz_buzz():
    for i in range(1, 50):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 5 == 0:
            print("Buzz")
        elif i % 3 == 0:
            print("Fuzz")
        else:
            print(i)
fizz_buzz()




        
    