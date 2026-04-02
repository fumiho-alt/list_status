def show_stats(numbers):
    count=len(numbers)
    total=sum(numbers)
    average=total/count
    maximum=max(numbers)
    minimum=min(numbers)

    print("numbers:",numbers)
    print("count:",count)
    print("sum:",total)
    print("average:",average)
    print("max:",maximum)
    print("min:",minimum)
numbers=[3,1,4,1,5,9,2,6]
show_stats(numbers)



