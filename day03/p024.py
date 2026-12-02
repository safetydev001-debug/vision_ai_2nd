#출입 판정 시스템
allowed = ["김안전", "이작업", "박관리"]
name = input("이름: ")
hour = int(input("시각: "))
has_id_card = input("출입증? ") == "y"
helmet = input("헬멧? ") == "y"
vest = input("조끼? ") == "y"
risk_score = int(input("위험점수: "))


denial = None   #거부사유 변수

#거부사유 입력
if name not in allowed:    #작업자 목록에 없는 이름
	denial = "미등록"
elif not (6 <= hour < 22):  #6시에서 10시 사이가 아닐 때
	denial = "야간 금지"
elif not has_id_card:  #출입증이 없을 때
	denial = "출입증"
elif not (helmet and vest):  #헬멧과 조끼 중 하나라도 착용이 안됐을 때
	denial = "PPE"
elif risk_score >= 80:  #위험점수가 80점 이상일 때
	denial = f"고위험"


#출력문
if denial is None:
    print("✅ 출입 허가")
else:
    print(f"출입 거부 - {denial}")