# Day 01 - 2026

def most_common(id):
    count = dict()
    multiplied= 1
    for x in id:
        count[x] = count.get(x, 0) + 1
    
    #tops = (sorted(count, key=count.get, reverse=True)[:3])
    tops = (sorted(count, key=count.get)[:3])
    
    for x in tops:
        multiplied = multiplied * int(x)

    return multiplied
def main():
    with open("input.txt", "r") as code:
        id_list = list(())
        for line in code:
            line = line.strip()
            id_list.append(line)
            #print(line)


        top_ids = most_common(id_list)
        print(top_ids)
        #print(len(top_ids))
        

if __name__ == "__main__":
    main()