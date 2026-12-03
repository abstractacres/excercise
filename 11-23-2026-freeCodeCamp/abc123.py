# Filename: abc123.py
# Purpose: Write a function that takes a string and returns and array mapping each letter in the alphabet to the number of times it appears in the string. 
# Author: [Christian Morgan](https://github.com/abstractacres)
# Date: 11/28/2026


#define function
def count_characters(sentence):
    alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    bingo = []
    #process sentence string
    lil_chr = (sentence.lower())
    clean_chr = lil_chr.replace(" ", "")
    #loop through alphabet to created mapped array
    for i in range(len(alphabet)):
        count = 0
        for j in range(len(clean_chr)):
            if alphabet[i] == clean_chr[j]:
                count +=1
            else:
                continue
        if count == 0:
            continue
        else:
            chrCount = alphabet[i] + " " + str(count)
            bingo.append(chrCount)
    return print(bingo)

sentence = "Bringing life to something that will outlive me, like growing a tree from seed, fufills me."

# The str below is better for trouble due to a simple predictable output
# sentence = "Abcaac xy Z!"
# Here is the expected output:['a 3', 'b 1', 'c 2', 'x 1', 'y 1', 'z 1']

#run function
count_characters(sentence)


