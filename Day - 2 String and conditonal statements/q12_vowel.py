# [ ] Q13. Vowel or consonant

# Take a single English alphabet character and check whether it is a vowel or consonant. Handle uppercase and lowercase.
# Input: E → Output: Vowel

alpha = input("enter your alphabet").lower()
vowels = ("aeiou")
if ( alpha in vowels):
    print("Its a vowel")
else:
    print("its a consonant")
