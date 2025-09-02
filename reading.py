with open("practice.txt","r")as f:
    # f.write("Hi everyone \n We are learning file I/O ")
    # f.write(" using Java .\n I like programing in Java .")
   data = f.read() 
new_data =data.replace("Java","python") 
print(new_data)
