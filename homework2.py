# exercise 2

# abt me

name = "juna"
print("name:", name)
print (type(name))

age = 28
print("age:", age)
print (type(age))

height = 1.66
print("height:", height)
print (type(height))

weight = 53
print("weight:", weight)
print (type(weight))

coded_before = True
print(coded_before)
print( type (coded_before))


# My wallet

wallet = 50 
coffee_price = 6
sandwich_price = 9

wallet = wallet - coffee_price - sandwich_price
print("left:", wallet)

# using //

money_after_coffees = wallet // coffee_price
print("left after coffees:", money_after_coffees)

# using %

more_coffees = money_left % coffee_price
print("left after coffees:", money_after_coffees) #left 0,5



# True & False

print(10 > 3) # My guess: True
print(10 == 10.0) # my guess: False (i thought 10 is int, 10.0 float and thats why:d otherwise values are same)
print("10" == 10) # my guess: False 
print(7 != 7) # my guess: False 
print(3 >= 3) # my guess: True
print(5 % 2 == 1) # my guess: True


# Even or Odd

number = int(input("Put the whole number "))
if number % 2 == 1:
    print("This number is odd. ")
else:
    print("This number is even. ")


# Grade

score = int(input("Put the score "))
if score <= 50:
    print("F")
elif score <= 60:
    print("E") 
elif score <= 70:
    print("D")
elif score <= 80:
    print("C")
elif score <= 90:
    print("B")
elif score <= 100:
    print("A")


# Taxi fare
# sample 1 :d wrong

distance = int(input("how many km is the ride? "))
first_twokm = 3
km_cost = 1.5
after_twokm = first_twokm // 2 + 1.5
total = after_twokm * distance
# print("Your fare is:" , total)

# semple 2
# was hard one for me cos i dont know math well :d i worked with AI but only based on asking questions not just giving answers.

distance = int(input("how many km is the ride? "))
first_twokm = 3
km_cost = 1.5
total = (distance - 2) * 1.5 + first_twokm
if distance <= 2:
    print(3)
else:
    print("need to pay", total )

# bonus
# i did this with AI only asking questions as a student not just giving the answers. that was a little bit difficult as well:d

temperature = int(input("Enter the temperature: "))
freezing = 0
cold = 10

if temperature <= freezing:
    print("you should wear a sweater and coat")
elif temperature <= cold:
    print("you should wear a coat")
else:
    print("you should wear a blouse")


weather = str(input("is it raining? Enter 'yes' or 'no'"))
if weather == "yes":
    print("you should have an umbrella. ")
else:
    print("you shouldn't have an umbrella. ")


### part 3


# უმრავლესობა ლოგიკაში სწორად მაქვს, უბრალოდ როცა პირველ დღეს რამეს გავაკეთებ, მერე დღემდე ვერ მიმაქვს მარტივად მავიწყდება რადგან
# კონსისტენტური ვარჯიში სჭირდება წერას. მაგალითად მეხუთე დავალებაში მაბნევდა დიაპაზონების განსაზღვრა, თავიდან დავიწყე პირიქით დაწერა
# მერე მივხვდი რომ მასე უაზროდ ბევრი კოდის წერა მიწევდა და დავიწყე საპირისპიროდ და ბევრად გამიმარტივდა. ჩემმა აგენტმა რაც 
# მითხრა არის ეს:
### ერთი საინტერესო საკითხი

##დაფიქრდი, რას გამოიტანს შენი პროგრამა, თუ მომხმარებელი შეიყვანს:

#- -10
#- 101

#ეს უკვე მოთხოვნილი დიაპაზონის გარეთაა, მაგრამ კარგი სავარჯიშოა ლოგიკური აზროვნებისთვის.

# ამასაც აუცილებლად ვცდი ჩემთვის, ან თავიდან დავწერ რადგან ალბათ 2 ხაზის დამატება დასჭირდება რაც ნულს ქვემოთ დიაპაზონს განსაზღვრავს
# და ასევე 100 ზემოთ.











