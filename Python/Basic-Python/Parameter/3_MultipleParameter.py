def disp(name,*marks):
    s=0
    l=len(marks)
    print("Name                 :",name)
    for i in range(0,l):
        print(i+1,"Marks                ",marks[i])
        s=s+marks[i]
    print("--------------------------------")
    print("Total                :",s)
    print("--------------------------------")
print("--------------------------------")
disp("Kaliya",45,36)
disp("Danish",65,32,56,78)
disp("Cecil",98,78,88,99)