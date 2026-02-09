file_read=open('list.py', 'r')
print("file in read mode")
print(file_read.read())
file_read.close()

file_write=open('list.py', 'w')
file_write.write("This is a list of my favourite movies")
file_write.write(" This Akshaj writing btw" )
file_write.close()

file_append=open('list.py', 'a')
file_append.write("\n1. The Shawshank Redemption\n2. Naruto \n3. The Cars\n4. Boss baby\n5. The Lion King")
file_append.close() 