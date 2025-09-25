# a = 10
# b = 16
# print(a > b)
# is_raining = True
# is_sunny = True
# is_rainbow = is_raining and is_sunny
# print(is_rainbow)
# Over_18 = True
# Has_good_grades = True
# discount = Over_18 or Has_good_grades
# print(discount)
# [and] truth table (a and b)

print()
print("CHALLENGE 2: WEATHER ADISVOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()
temperature = 80
is_raining = True
is_snowing = True
if temperature > 75 and not is_raining:
    print("wear shorts and a t-shirt!")
else:
    if temperature <= 32 or is_snowing:
        print("wear a heavy coat and boots!")
    else:
        otherwise = "Dress comfortably!"
# TODO: Create a variable called 'temperature' and assign it a number (try 80 first)
# TODO: Create a variable called 'is_raining' and assign it True or False
# TODO: Create a variable called 'is_snowing' and assign it True or False
# TODO: Write an if statement using 'and' and 'not': if temperature > 75 and not is_raining
# TODO: Inside the if, print "Wear shorts and a t-shirt!"
# TODO: Add an else statement
# TODO: Inside the else, write another if using 'or': if temperature <= 32 or is_snowing
# TODO: Inside that if, print "Wear a heavy coat and boots!"
# TODO: Add a final else that prints "Dress comfortably!"
# TODO: Test with different values:
#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=False