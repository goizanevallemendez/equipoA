def fizzbuzz ( num ) -> list:
    array = []
    for i in range( 1, num+1 ):
        if i%5 == 0:
            array.append("Buzz")
        else:
            array.append( i )
    return array