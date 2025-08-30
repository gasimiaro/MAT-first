abd ="abdefghijklmnoprstvyz"
# with open('level1_full.in') as reader :
# with open('level1.in') as reader :
with open('level1_sub.in') as reader :
    nb = reader.readline()

    for _ in range(int(nb)):
        line = list(reader.readline().split())
        res = []
        for mot in line:
            new = ""
            for i,v in enumerate(mot):
                if i ==0 :
                    new += v  

                if i >0:
                    av = abd.index(mot[i-1])+1
                    cur = abd.index(v) + 1
                    ind = cur - av  
                    while ind < 0 :
                        ind += 21
                    ind -=1
                    new += abd[ind]

            res.append(new)  

        print(" ".join(res))
        t= " ".join(res) + "\n"
        # with open('level1.out', 'a')as writer:

        with open('level1_sub.out', 'a')as writer:
        # with open('level1_full.out', 'a')as writer:
            writer.write(t)
                    


                    





    