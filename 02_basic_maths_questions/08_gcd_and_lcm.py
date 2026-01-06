def gcd_app_1(a,b): #brute force
    if a==0 or b==0 :
        return a or b
    elif a==b:
        return a
    else:
        gcd = 1
        for i in range(1,min(a,b)+1):
            if a%i==0 and b%i==0:
                gcd = i 
        return gcd



def gcd_app_2(a,b): # GCD BY EUCLIDEANS ALGORITHM
    if a==0 or b==0:
        return a or b
    return gcd_app_2(b,a%b)

"""
Time & Space Complexity

Time Complexity: O(log(min(a, b)))

Space Complexity: O(log(min(a, b))) (due to recursion stack)

"""
    
def lcm(a,b):
    lcm = (a*b) / gcd_app_2(a,b)
    return lcm

print(gcd_app_2(15,50))
print(lcm(15,50))