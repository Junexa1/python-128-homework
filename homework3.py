# favorite films

films = ["Stalker", "Ghost in the shell", "Fantastic Planet"]
print(films[0])
print(films[-1])
print(len(films))
films.append("Alphaville")
films.pop(0)
print (len(films))
print(films)


# 2.

numbers = [10, 20, 30]      
numbers.append(40)          
numbers[0] = 5              
print(numbers)              #[5,20,30,40]
print(len(numbers))         #4
print(numbers[-1])          #40
print(10 in numbers)        #error 


# 3.

names = ["Chandler","Rachel","joe","Phoebe"]

for name in names:
    print("Dear",name,", come to my party!")    #couldnt point comma at the correct position, interesting how to put it with name.
print(names)


4.
freezing_days = 0
total = 0
temperatures = [4, -2, 0, 7, -5, 3, 7]
for temperature in temperatures:
    total = total + temperature
    if temperature < 0:
        print("It was freezing with temperature of", temperature)
        freezing_days = freezing_days + 1
print("total days when temperature was below 0, were", freezing_days)
average = total / len(temperatures)
print(average)

# ar iyo martivi amocana, cvladebis sheqmna, if da for- is mofiqreba ar gamchirdvebia magram sad ra udna damewera, indentation iyo rtuli:d
# gavakete daxmarebit zog sakitxshi, mxolod kitxvebis da axsnis mixedvit, ara pirdapir pasuxebis mocemit.   

5.

number = int(input("Put the whole number: "))
while number > 0:
    print(number)
    number = number - 1
print("Go!")

# 0is shemtxvevashi daibechda mxolod Go! da asec iyo pirobashi. cota mereoda isev ganlageba sabolood aseti saxe miigo.

    
6.
# it was also difficult because we have to know syntax, how to locate code in the block, math. thinking..

price = int(input("Enter the price: "))
count = 0
total = 0
while price != 0:
    count = count + 1
    total = total + price
    price = int(input("Enter the price: "))
print("The amount of prices:", count,"and here we got the total price:", total)
if total >= 50:
    discount = total / 100 *10
    new_total = total - discount
    print("The price with dicount:", new_total)
else:
    print("You dont have a discount!") 


# part 3.

#   ძალია  კარგად ამიხსნა მეექვსე დავალება რომელიც ძალიან გამიჭირდა, ჩემი მთავარი სუსტი წერტილი იყო გამეაზრებინა როგორ
# გადამექცია პითონის კოდად მათემატიკური მოქმედება როცა მეორედ ვეკითხები ფასს და ვინახავ ცვლადში. ახლაც მიჭირს თავიდან ბოლომდე
# კოდის ახსნა:დ ძალიან განვიცდი რომ ეგრევე ვერ ვწერ კოდს მიუხედავად იმისა რომ ასეთი ამოცანა გავაკეთე მანამდე.
#   მეორე იყო ფაქტორი რომ უნდა გამემეორებინა ინფუთ ოპერაცია რადგან მეორედ შემენახა ცვლადი, ტვინში კონსრქციასავით წარმომიდგენია
# ყველა ოპერატორი და რატომღაც გაერთიანება მიჭირს ან იმის გააზრება რომ შესაძLოა სხვადასხვა ოპერაცია რამდენჯერმე გავიმეორო.
# ვფიქრობ თვითონ კოდის ბლოკის აწყობა ბევრად მიჭირს ვიდრე ზოგადად პირობის გააზრება,ეს კი აგენტმა იდეალურად დამილაგა.

#   არასწორად მქონდა ბევრი რამ, განლაგება, ციკლის გარეთ მეწერა ბევრი რამ რაც რეალურად შიგნით უნდა ყოფილიყო განმეორებითი
# ოპერაციისთვის. ასევე ამერია ცვლადების ჩაწერა, ტოტალს ვუმატებდი ქაუნთს.(როცა ყველაფერზე ერთად ვფიქრობ მარტივად ვიბნევი.)
# ვერ ვიგებდი რატომ მჭირდებოდა პირობაში ტოტალი და ქაუნთი ნულის ტოლი. მოკლედ ახალი იყო ჩემთვის კოდის წერის ლოგიკა.
# რაც აგენტმა იპოვა ყველაფერი სწორი იყო რადგან პირობას ვაძლევდი ზუსტად, თუ რა მჭირდებოდა ამოცანიდან. 



    

