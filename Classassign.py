class Classassignment():
    def Subfields():
        print("Sub-fields in AI are:")
        num=('Machine Learning')
        print(num)    
        num1=('Neural Networks')
        print(num1)    
        num2=('Vision')
        print(num2)    
        num3=('Robotics')
        print(num3)    
        num4=('Speech Processing')
        print(num4)    
        num5=('Natural Language Processing')
        print(num5)    
        

    def oddeven():
        num=int(input("Enter the number"))
        if(num%2==0):
            print(num,"is Even number")
        else:
            print(num, "is Odd number")        
            

    def percentage():
        sub1=int(input("Subject1="))
        sub2=int(input("Subject2="))
        sub3=int(input("Subject3="))
        sub4=int(input("Subject4="))
        sub5=int(input("Subject5="))
        Persub=100
        tsub=5
        tmm=(Persub*tsub)
        num=(sub1+sub2+sub3+sub4+sub5)
        print("Total:",num)
        percen=((num/tmm)*100)
        print("Percentage:",percen)
        

    def Eligible():
        gender=input("Your gender:")
        age=int(input("Your age:"))
        if(gender=='male'):
            if(age>21):
                print("Eligible")
            else:
                print("Not Eligible")
        if(gender=='female'):
            if(age>18):
                print("Eligible")
            else:
                print("Not Eligible")      
                

    def triangle():
        Height=int(input("Height:"))
        Breadth=int(input("Breadth:"))
        num=((Height*Breadth)/2)
        print("Area Formula:(Height*Breadth)/2")
        print("Area of Triangle:",num)
        Height1=int(input("Height1:"))
        Height2=int(input("Height2:"))
        Breadth1=int(input("Breadth:"))
        num1=(Height1+Height2+Breadth1)
        print("Perimeter formula: Height1+Height2+Breadth")
        print("Perimeter of Triangle:", num1)
