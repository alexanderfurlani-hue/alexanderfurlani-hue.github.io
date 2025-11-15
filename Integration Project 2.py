# Sitting At a Restaurant
# Alexander Furlani


print("""Welcome to the restaurant!""")

name = input("Could I please have your name on the reservation? ")
# this assigns name with a boolean value

print("Hello, " + name + " I am happy to serve you today!")
# this print sequence puts the names value into the prompt

seats = int(input("How many people will be seated tonight? "))

print(f"Great, your table number is {seats ** seats}.")

follow = "Please, " + "follow me this way."
# this plus sign simply adds a space to the prompt after the ","

print(follow)  # the hostess tells the guest to follow her to the table

print("We have the follow entrees tonight, red snapper, steak, and sushi")

snapper = 26.8

steak = 18.8

sushi = 14.6

menu_prices = [26.8, 18.8, 14.6]

print("These are their prices in USD, in order.")

print(menu_prices)

print(f"If you want tonight's sushi special, it will cost {sushi * 2}.")
# this f string multiplies the sushi value by two

special = 29.2

print(f"However, if you're a member you can pay {special / 4}.")
# this f string results in the special value being divided by "+"
# 4 and includes "+" to add a space

print("I can give you more time to decide before I come back")
print("...\n...\n...")

print("Actually, I should ask how much money you're willing to spend here.")

# when the user inputs a number above 50 the server is happy because he's
# greedy
# but if it is below 50 the server gets disrespectful
money = (int(input("How much: ")))
if money >= 50:
    response = "Of course sir right away, what would you like?"
elif money <= 49:
    response = "What do you want?"

print(response)

print("Overall, how many stars would you give my service?")

stars = int(input("How many stars will you give?"))

if stars < 0:
    print("Rating can't be negative sir...")

elif stars > 5:
    print("Thank you! But the rating must be 5 or lower.")

elif stars == 5:
    print("Thank you so much!")

elif stars >= 4:
    print("Thank you!")

elif stars >= 2:
    print("Thanks for the feedback...")

elif stars >= 0:
    print("Sorry for the horrible service I guess...")

print("'Then, you decide to go get an espresso after your fantastic dinner.'")

print("'While crossing the street you see a pedestrian sign counting down.'")


def seconds(n=10):
    while n > 0:
        print(n)
        n -= 1

print("'You are then distracted by a nearby club'")

print("You approach the bouncer, and he asks for your age and id")

age = int(input("Enter your age: "))
id_input = input("Do you have your id? (yes/no): ")

has_id = (id_input.lower() == "yes")

if age >= 18 and has_id:
    print("You can enter.")
else:
    if not has_id:
        print("You must have an id to enter, sorry.")
    else:
        print("Sorry, you're too young to enter.")

print("Assuming that you got in, you approach the bar and ask for a drink.")

age = 21
can_drink = True

if age >= 21 or can_drink:
    print("What would you like to drink, says the bartender")

print("You finish your drink and dance for a minute")
print("Leaving the club you decide its time for an energy drink")

energydrink_list = ["c4", "redbull", "celcius"]
new_list = []
for drink in energydrink_list:
    new_list.append(drink.upper())
# adds the capatalized version of all the energy drinks
print(new_list)



'''
for numbered lists
favorite = input("Enter your favorite ice cream flavors: ")
for x in range(1,5):
    print(str(x) + ".", favorite, end="\t")



grade = (int(input("enter your grade: ")))
if grade >=9:
    letter-grade = "A"
elif grade >= 8:
    letter-grade = "B"


while loop

x=0
while x<20
    print(x)
    x=x+1
'''
