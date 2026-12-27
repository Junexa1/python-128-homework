import random - we're telling Python that we need to be imported library(module) random. 

random - actually helps us to work with random integers.

secret_number = random.randint(1, 100) - secret_number is a variable , kinda box that we are keeping value or definition of something.

= - it is determined as Assignment operator.

. - it gives us access to the random module, means we can use all tools that are kept in this module.

randint - it chooses one random integer, actually it follows shortened names of Random/Integer = RandInt, in which 1 is the lowest and 100 the highest. (function that gives random integer)

to sum up, we are telling computer to choose one integer randomly and keep that value in the variable "secret_number".

tries = 0
here we created another variable, where we kept 0 tries because its the starting point of attempts of the player. it means player hasnt tried yet.

while True: - those are the participants of the loop, loop is the tool that gives up possibility to repeat actions many times until its correct. after this there starts whole code block.

 try:
        guess = int(input("Guess a number from 1 to 100: "))
    except ValueError:
        print("Please enter a whole number.")
        continue
we are telling Python to start tring givig an answer that player puts on it and if its not whole number then he/she has to chage it and it must be integer. Python starts doing orders in function from inside to outside so it starts with input and after giving it meaning of integer instead of string. and the final result is the variable guess. so ValueError is the moment when Python gets strings,decimal numbers except integers.

continue - just repeat the loop again, so it asks player to put integer in it in case of wrong input.

tries += 1 - its shortened way of tries = tries + 1, calls counter variable

if guess < secret_number:
        print("too low")
    elif guess > secret_number:
        print("too high")
    else:
        print("correct")
        print("Total tries:", tries)
        break

now, its easy logicaly, if guess number that player put is less then randomly computer chose that print "too low"
elif - else if 
else - it would be correct and loop is done.
break - end of loop


function - is collection of instructions that does specific order.
module - collection of functions.

4. 
the third line picks the secret number;
8th line reads what player types with input;
break stops the game;

5.
i changed it on two places.
typing banana gives me friendly answer and code works anyway i dont have error. because i have valueerorr that handles the problem in case of string.






