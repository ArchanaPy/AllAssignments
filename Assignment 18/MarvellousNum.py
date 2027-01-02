# Module to check given number is prime or not

def ChkPrime(ListPrime):
    ResultList=[]
    for i in ListPrime:
        cnt=0
        for j in range(1,(i+1)):
            if i%j==0:
                cnt=cnt+1
        if cnt==2:
            ResultList.append(i)
    return ResultList
