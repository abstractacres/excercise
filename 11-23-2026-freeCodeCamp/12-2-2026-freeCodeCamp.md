# Log Entry: December 2, 2026
[return to main ↩️](./11-23-2026-freeCodeCamp_main.md)

* **12:48 PM:** Perhaps I have more fun writing documentation than writing code. Everyone has a vice. I am pulled in between 2 directions. Writing a program that satisfies the freeCodeCamp critieria *or* giving it 30 - 60 minutes more of thought and then moving on. I have a tip sourced from my professor to help me get started today. 


## Problem-solving 🧩

### CYCLE 1 🔁

**Problem/Hypothesis:** According to my professor...

>The problem is the split() function. By default it splits on whitespace, so since you already removed the whitespace it just returns the whole string in a single element.  I don't think there's any need to split here as myStr[i] returns the ith character of myStr, so you can index the string directly.

**Attempt:** 

When processing the string input, I did not `split()` the string to unnecessarily make a one item list. I got the following result. 

```
['a 1', 'a 2', 'b 3', 'd 4', 'e 5', 'e 6', 'e 7', 'e 8', 'e 9', 'e 10', 'e 11', 'e 12', 'e 13', 'e 14', 'f 15', 'f 16', 'f 17', 'f 18', 'g 19', 'g 20', 'g 21', 'g 22', 'g 23', 'h 24', 'h 25', 'i 26', 'i 27', 'i 28', 'i 29', 'i 30', 'i 31', 'i 32', 'i 33', 'i 34', 'k 35', 'l 36', 'l 37', 'l 38', 'l 39', 'l 40', 'l 41', 'l 42', 'm 43', 'm 44', 'm 45', 'm 46', 'n 47', 'n 48', 'n 49', 'n 50', 'o 51', 'o 52', 'o 53', 'o 54', 'o 55', 'r 56', 'r 57', 'r 58', 'r 59', 's 60', 's 61', 's 62', 't 63', 't 64', 't 65', 't 66', 't 67', 't 68', 'u 69', 'u 70', 'v 71', 'w 72', 'w 73']
 
```

**Notes:** 

* Yay! I need to review the counting loop structure. I should probably also test my function with a smaller sentence with known occurences for each chracter. 


### CYCLE 2 🔁

**Problem:** I'm not sure what my program is actually counting. I have to work backwards from the symptoms...

* The first two items in the array are `a 1` and `a 2`. Ideally, I would want to see only `a 2`. In my original sentence, the letter "a" appears twice. Once in the word, "that", and second in the word, "a". 
* The third item in the array is `b 3`. Ideally, I would want to see `b 1` instead. The letter "b" only appears once in the world "Bringing".

Referencing the code below, I think am appending entries to the array before the count can build up. 

```
#loop through alphabet to created mapped array
    for i in range(len(alphabet)):
        for j in range(len(clean_chr)):
            if alphabet[i] == clean_chr[j]:
                count +=1
                chrCount = alphabet[i] + " " + str(count)
                # ⚠️ every outdated version of the count are appended to the array?
                bingo.append(chrCount)
            else:
                continue
```

After running the program with the test sentence, "Abcaac xy Z!", it became clear to me that the count is not specific to each character. Every time a letter in the sentence appears in the alphabet, the count is updated. I need a new count per letter. 

**Hypothesis:** If I move the step of appending to the array and initiate `count = 0` to the outer loop, then the I will have a new count per iteration of the outer loop. 

**Attempt:** Here is my output after making proposed changes:

```
['a 3', 'b 1', 'c 2', 'd 0', 'e 0', 'f 0', 'g 0', 'h 0', 'i 0', 'j 0', 'k 0', 'l 0', 'm 0', 'n 0', 'o 0', 'p 0', 'q 0', 'r 0', 's 0', 't 0', 'u 0', 'v 0', 'w 0', 'x 1', 'y 1', 'z 1']
```

**Notes:** Yessah! It is starting to feel like a game. The last step is to fufill the following criteria: "Do not return a count of letters that are not in the given string."

### CYCLE 3 🔁

**Problem:** My array includes entries for letters that do not appear in the sentence input. 

**Hypothesis:** If I add a simple if-else statement to outer-loop, then counts equaling zero will be filter out before being appended to the final array. 

**Attempt:** Bingo!

```
['a 3', 'b 1', 'c 2', 'x 1', 'y 1', 'z 1']

```
