def is_leap(year):
    if year%4==0 or year%100!=0:
        return True
    else:
        return False
    return is_leap

year = int(input())
print(is_leap(year))