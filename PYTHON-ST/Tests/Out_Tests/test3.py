

# THIS TEST IS GIVEN BY SPARSHA.


def sentence(sen):
 
    length=len(sen)
    vowel=0
    const=0
    for i in range(0,length):
        char=sen[i]
        if (char=='a' or char=='e' or char=='i' or char=='o' or char=='u'):
            vowel+=1
        elif(char==' '):
            continue
        else:
            const+=1
            
    
    reversed_sentence=sen[::-1]

    return vowel,const,reversed_sentence

userinpt=input("\nEnter the sentence: ")

vowel,const,reversed_sentence=sentence(userinpt)

print(f" \nThere are {vowel} vowels, {const} consonents and '{reversed_sentence}' is the required reversed sentence.\n " )
