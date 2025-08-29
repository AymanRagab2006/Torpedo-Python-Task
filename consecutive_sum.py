def find_consecutive_sum(n):
   
   if n % 3 == 0:
       a = n // 3 - 1
       b = a + 1
       c = a + 2
       
       return (a,b,c)
       
   else:
       return None
   