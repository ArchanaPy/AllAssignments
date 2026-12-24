# Program to check whether character is vowel or consonent

def ChkVowelConsonent(char):
    vowel_list= " a e i o u"
    if char in vowel_list:
        return "Vowel"
    else:
        return "Consonent"

def main():
    ch = str(input("\nEnter a character = "))
    if len(ch)==1:
        if ChkVowelConsonent(ch)=="Vowel":
            print("\nEntered character ",ch," is vowel")
        else:
            print("\nEntered character ",ch," is consonent")
    else:
        print("\nEnter only one character")

if __name__=="__main__":
    main()
