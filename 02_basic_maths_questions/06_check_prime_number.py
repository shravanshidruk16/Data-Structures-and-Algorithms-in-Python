def check_prime(number):
    if number == 1:
        return False
    elif number == 2:
        return True
    else:
        for i in range(2,number+1):
            if number%i==0 and i!=number:
                return False
        return True
    
if __name__ == "__main__":
    print(check_prime(19))
