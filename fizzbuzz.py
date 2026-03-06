
def fizzbuzz(n:int)->list:
    array = []
    for i in range(1,n+1):
        if i%3 ==0 and i%5==0:
            array.append("Fizzbuzz")
        elif i%5 == 0:
            array.append("Buzz")
        elif i%3==0:
            array.append("Fizz")
        else:
            array.append( i )
    return array

