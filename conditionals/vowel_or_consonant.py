given_charecter1 = input("Enter only one charecter: ")
given_charecter = given_charecter1.upper()
if(len(given_charecter1)==1 and given_charecter1.isalpha()):
    if(given_charecter == "A" or given_charecter == "E" 
     or given_charecter == "I" or given_charecter == "O"
     or given_charecter == "U"):
        print(f"{given_charecter1} is vowel ")
    else:
        print(F"{given_charecter1} is consonant ")


else:
    print('''Invalid!
          Enter only character ''')