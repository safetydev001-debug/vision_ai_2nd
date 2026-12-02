#작업 결정
hour = int(input("시각: "))  #시각 입력받음
helmet = input("헬멧? ") == "y"  #헬멧착용여부 입력받음
risk = int(input("점수: ")) #위험점수 입력받음

factor = 1.0 if 9 <= hour < 18 else 1.5
#시간이 9~18시 사이이면 1.0, 아니면 1.5
adjusted = risk * factor
#위험점수에 factor 곱하기

if not helmet: print("거부: PPE")  
#헬멧 안씀->거부 출력
elif adjusted >= 80:
    print(f"거부: {adjusted:.1f}") 
    #헬멧 썼지만 조정점수가 80점 이상 -> 거부
else: 
    print(f"허가 ({adjusted:.1f})")  
    #헬멧 썼고 조정점수 80점 미만 -> 허가