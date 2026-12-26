# level1.py
# 1.
print("10 + 5")         # 10 + 5
print(10 + 5)           # 15
print("10" + "5")       # 105
print("10 + 5 =", 10 + 5)   # 10 + 5 = 15
print("-" * 10)         # syntaxerror
print(20 - 4 * 3)       # 8
print((20 - 4) * 3)     # 48
print(17 // 5, 17 % 5)  # 3 2

# 2.
print("8 + 4 =", 8 * 4) # 8 + 4
print("8 - 4 =", 8 - 4) 
print("8 / 4 =", 8 // 4)# 8 / 4 აქ მეორე ოპერატორი მთელ ნაწილს ტოვებს და მაინც 2ია და ზუსად ვერ ვხვდები პითონისთვის რა განსხვავება იქნება.
print("8 ** 2 =", 8 * 2)# 8 ** 2


# 3.

day_hours = 24
hour_minutes = 60 * 60
day_seconds = day_hours * hour_minutes
print(day_seconds)

# first exc. needs 60 two times because we need 60 seconds and 60 minutes of 1 hour and 1 minute.

year_days = 365
day_hours = 24
year_hours = year_days * day_hours
print(year_hours)

movie_minutes = 135
hour_minutes = 60
movie_hours = movie_minutes // hour_minutes
movie_hrs_mins = movie_minutes % hour_minutes
print(movie_hours, movie_hrs_mins)


# level2.py
# 4.

print (type(12))          # int
print (type("12"))        # str
print (type(12.0))        # float
print (type(False))       # boolean
print (type("False"))     # str
print (type(12 / 4))     # float
print (type(12 // 4 ))    # int
print (type("12" * 2 ))   # error ! 


# 5

savings = 120
present = 45
bought_book = 30
half_bro = (savings + present - bought_book) / 2
print(half_bro)

# variable savings is integer, variable half_bro is float, when we devided last money on 2, result is float with reminder 5.

# 6.

apples = 5              # int 5
pears = apples          # 5 = 5
apples = apples + 3     # apples = 5 + 3
print(apples, pears)    # 8, 5
pears = pears * 2       # 5 * 2 
print(apples, pears)    # 8, 10
apples = pears          # 10 = 10
print(apples, pears)    # 10 = 10 because right value always = left one

# 7.

room_length = 6
width = 4
price_per_metre = 18
floor_S = 6 * 4
print(floor_S)

room_P = 2 * (6 + 4)
print(room_P)

new_floor_price = floor_S * price_per_metre
print(new_floor_price)


# 8.
# broken.py
# correct version. there were a few mistakes, Price(P), 2nd(never start with numbers) and Total - while variable is total and comma
price = 15
second_price = 20
total = price + second_price
print("Total:", total)


# level3.py

# 9.

x = 8
print(x > 8)       # false
print(x >= 8)      # true
print(x != 8)      # false
print(x % 4 == 0)  # true
print(x / 2 == 4)  # true
print(x == "8")    # false
print("Tbilisi" == "tbilisi")  # false


# 10.

battery = int(input("Enter your battery percentage: "))
if battery <= 19:
    print("Charge your phone! ")
else:
    print("You are fine. ")

# 11.

speed = 130

if speed > 60:
    print("Too fast. Fine: 50 lari")
elif speed > 100:
    print("Much too fast. Fine: 150 lari")
else:
    print("Good speed")

# რადგან პითონი თანმიმდევრობით უშვებს კოდს, ამ ამოცანაში ის პირველი პირობის მერე აღარ წავა, რადგან 130 უკვე მეტია 60ზე. 
# ჩემი აზრით აქ გვჭირდება ინფუთი რომ სხვადასხვა სიჩქარეები გამოვთვალოთ.

speed = int(input("Enter the car's speed in km/h: "))

if speed <= 60:
    print("Good Speed")
elif speed <= 100:
    print("Too fast. Fine: 50 lari")
else:
    print("Much too fast. Fine: 150 lari")


# შესწორებული კოდით 101-130 ზე დაუწერს 150 ლარიან ჯარიმას. იმიტომ რომ 101 დან ზემოთ უკვე ძალიან სწრაფად გადაადგილდება მანქანა.


12.

# idk, i can assume but im not sure and i prefere to learn first. i can do it with AI anyways.. 
# i think both are correct. i dont know why we need elif then. 

13.

name = (input("Enter your name: "))
year = int(input("Enter your birthday year: "))

birthday = 2030 - year
print(name, "turns", birthday ,"in 2030")

