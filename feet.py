from functions import split, convert
feet_inches = input("Enter feet and inches: ")  # 3 4
res = split(feet_inches)
feet = res[0]
inch = res[1]
ans = convert(feet, inch)
print("height in meters:", ans)
if ans < 1:
    print("Kid is too small")
else:
    print("Kid can enjoy the ride")
