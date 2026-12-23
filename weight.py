# weight = int(input("Please enter weight"))
# unit = input("Please enter unit kgs or pounds")
# newUnit = unit.lower()

# if unit == 'kg' :
#     weight_in_pounds = weight * 2.2
#     print(f'Your weight in poounds is {weight_in_pounds} lbs')
# elif unit == 'pounds' :
#     weight_in_kgs = weight * 0.45
#     print(f'Your weight in kilograms is {weight_in_kgs}')
# else:
#     print("Invalid unit")

numbers = [2, 2, 2, 2, 5]
for x_count in numbers:
    output = ''
    for count in range(x_count):
        output += 'x'
    print(output)    