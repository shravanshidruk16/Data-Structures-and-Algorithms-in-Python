def reverse_digits(number):
    num = number
    print(f"Your number is: {number}")
    print(f"Your reversed number is: ",end="")
    while num>0:
        rem = num % 10
        print(rem , end="")
        num //= 10
    

if __name__ == "__main__":
    reverse_digits(1605)