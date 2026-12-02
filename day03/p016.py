# 목표: 3가지 PPE 착용 여부를 and / or / not 으로 검사한다

# y를 입력하면 True, 그 외는 False
h = input("헬멧? (y/n): ").lower() == "y"
v = input("조끼? (y/n): ").lower() == "y"
m = input("마스크? (y/n): ").lower() == "y"

# (1) 모두 착용
if h and v and m:
    print("✓ 모든 PPE 착용 - 진입 허용")
# (2) 하나라도 미착용
elif not h or not v or not m:
# elif h or v or m:   #어차피 위에서 모두 착용인 것은 걸러졌으니까, 그냥 or문으로 해도 된다는 것이다.
    print("✗ 미착용 항목 있음 - 진입 차단")

# (3) 착용 개수 세기 : True는 1, False는 0으로 계산된다
count = h + v + m
print(f"착용 {count}/3")
if count == 0:
    print("PPE 전혀 없음")