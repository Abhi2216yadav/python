 
with open("practice.txt","r")as f:
      
     data=f.read()
     nums =data.split(",")
     count=0
     for val in nums:
          if(int(val)%2==0):
              count +=1

print(count)               
#update practice.txt file
# with open("practice.txt","r")as f:
# #     f.write("11,23,46,68,45,24,32")
#      data=f.read()
#      new_data=data.replace("23","22")
#      print(new_data)