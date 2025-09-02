def print_list(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)

sub=["hindi","english","math","phy","chem"]    
print_list(sub)