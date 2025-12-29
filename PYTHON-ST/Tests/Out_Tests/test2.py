
def alizqstn(user_list,target_num,result_list):
    

    for i in range(0,len(user_list)):
        for j in range(i+1,len(user_list)):
            sum=user_list[i]+user_list[j]
            if (sum==target_num):
                result_list.append(i)
                result_list.append(j)
        
    print(result_list)
        
alizqstn([4,5,7,6,10,11,20],10,[])
