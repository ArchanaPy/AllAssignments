def main(listvalues):
    b=list()
    for i in range(len(listvalues)):
        if listvalues[i]%2==0:
            pass
        else:
            b.append(listvalues[i])
    return(b)

if __name__=="__main__":
    c= list()
    c= main()
    print(c)
        