def add(nums1,nums2):
    return nums1+nums2

def sub(nums1,nums2):
    return nums1-nums2

def mul(nums1,nums2):
    return nums1*nums2

def div(nums1,nums2):
    return nums1/nums2

def avg(nums1,nums2):
    return (nums1+nums2)/2

print("Enter the operator- \n\
       1:-Addition \n\
       2:-Subtraction\n\
       3:-Multiply\n\
       4:-Division\n\
       5:-Average")

select = int(input("Enter the operator(1,2,3,4,5):-"))

nums1 = int(input("Enter the First Number:-"))
nums2 = int(input("Enter the Second Number:-"))

if select == 1:
    print("Addition is:-",\
          add(nums1,nums2))
    
elif select == 2:
    print("Subtraction is:-",\
          sub(nums1,nums2))
    
elif select == 3:
    print("Multiplication is:-",\
          mul(nums1,nums2))
    
elif select == 4:
    print("Division is:-",\
          div(nums1,nums2))
    
elif select == 5:
    print("Average is:-",\
          avg(nums1,nums2))