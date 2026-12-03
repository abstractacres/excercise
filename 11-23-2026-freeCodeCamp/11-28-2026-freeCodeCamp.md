# Log Entry: November 28, 2026
[return to main ↩️](./11-23-2026-freeCodeCamp_main.md)


* **12:35 PM:** I'm currently reviewing my notes for the [11/23/2026 Character Count freeCodeCamp Daily Coding Challenge](https://www.freecodecamp.org/learn/daily-coding-challenge/11-23). Minutes ago, I spent time befuddled. Should I work on the challenge in freeCodeCamp's interactive environment? Should I write my documentation notes directly in GitHub or in this dark and cozy Visual Studio Code environment? I feel ridiculous. Anywayz, here's our goal:

        "Sentence string I am" --> 🟦 ---> An array mapping the alphabet with counts of how many times each letter appeared in the string input


* **1:47 PM:** After disabling auto-generated suggestions in Visual Studio Code and referencing w3Schools, I finallly have enough code to get my first error. Yay! See the "Problems" section below.
  

## Questions 💡
* How does Python know that an array is an array and not a list?
* Why, in the freeCodeCamp demo, are the input and return value names identical?

## Problem-solving 🧩

### CYCLE 1 🔁

**Problem:** [11/28/26 1:56 PM] After running abc123.py, the terminal returned, "**Type error:** 'list' object cannot be interpreted as an integer", when I attempted to index through a list of characters. Below, is my problematic program:

```
#define function
def count_characters(sentence):
    alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    count = 0
    bingo = []
    for i in range(alphabet): # ⚠️ Type Error ⚠️
        for j in range(sentence):
            if i == j:
                count +=1
                chrCount = i + " " + count
                bingo.append(chrCount)
    return print(bingo)

sentence = "Bringing life to something that will outlive me, like growing a tree from seed, fufills me."

#run function
count_characters(sentence)

```

**Hypothesis:** If I utlize the `len()` function, then the Type Error will be resolved. 

**Attempt:** 

```
  for i in range(len(alphabet)):
        for j in range(len(sentence)):
        ...
```

**Notes:** I now have a new error (yay!), which reads "**Type Error:** unsupported operand type(s) for +: 'int' and 'str'". I will try to adjust for the new integer values stored in `i` and `j`, as well as consider a few of the constraints of the challenge such as

* Treat upper and lowercase letters as the same letter when counting.
* Ignore numbers, spaces, punctuation, etc.
* All returned letters should be lowercase.
* Return the count and letter in the format "letter count". For instance, "a 3".
* Do not return a count of letters that are not in the given string.

Next log entry [here ➡️](./12-2-2026-freeCodeCamp.md)