def validate_card(id):
    sum = 0
    for i in range(0,len(id)):
        sum=sum+int( id[i] )
    if sum%10 ==0 and len(id)==16:
        return True
    else:
        return False