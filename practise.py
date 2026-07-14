def q(a):
    try:
        a = float(a)
        return a
    except ValueError:
        print("輸入錯誤")
        return None

class student:
    def __init__(self,name,height,weight):
        self.name = name
        self.height = height
        self.weight = weight
        self.bmi = round(self.weight/((self.height/100)**2),1)

    def stu_bmi(self):
        return f"姓名:{self.name}，身高:{self.height}，體重:{self.weight}，BMI:{self.bmi}"

dic = {}

while 1:
    name = input("請輸入學生姓名:") 
    if name == " ":
        print("輸入為空")
        break
    h = input("請輸入學生身高:")
    if h == " ":
        print("輸入為空")
        break
    h=q(h)
    w = input("請輸入學生體重:")
    if w == " ":
        print("輸入為空")
        break
    w=q(w)
    dic[name] = student(name,h,w)
    
    
for t in dic.values():
    print(t.stu_bmi())
    