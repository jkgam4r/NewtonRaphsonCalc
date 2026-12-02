import math

def func(x): #takes x value, returns calculated f(x) 
    return (x * math.exp(-x) + 1)

def derivative(x): #takes x value, returns calculated f'(x)
    return (math.exp(-x) * (1 - x))

def newtonfunc(func, derivative, xn):
    try:
        looped = 0
        while looped < 100:
            newx = xn - (func(xn)/derivative(xn))
            print (f"Iteration {looped + 1} : Root estimate : {newx}")
            if round(xn, 5) == round(newx, 5):
                print("Root found to 5dp : ", newx )
                return newx
            looped+=1
            xn = newx
        print("failed to find root")
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
        
newtonfunc(func, derivative, 1)
        