#______________________Hashing________________________#

size=5
table=[[]for _ in range(size)]

# Insertion in hash table with seperate Chaining
def hash_insert(key):
    index=key%size
    table[index].append(key)

hash_insert(5)
hash_insert(10)
hash_insert(7)

for i in range(size):
    print(i,":",table[i])

# Searching
def search_hash(val):
    index=val%size
    for value in table[index]:
        if value==val:
            return True
    return False        

##### Insertion with Linear probabing

size=6
table=[NONE]*size

def insert_Linear(key):
    index=key%size

    while table[index]is not NONE:
        index=(index+1)%size

    table[index]=key