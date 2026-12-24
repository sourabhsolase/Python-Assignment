
#Q1.Write a program which accepts one character and check whether it is vowel or consonant 

def CheckVowal(vol):

    if (vol=='a' or vol=='e' or vol=='i' or vol=='o' or vol=='u' ):

        print("Charater is vowel")
    else:
        print("Character is consonant")
            
def main():

    char=str(input("Enter the character :"))

    CheckVowal(char.lower())

if __name__=="__main__":
    main()    