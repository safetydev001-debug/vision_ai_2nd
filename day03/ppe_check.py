#ppe 체크

has_helmet = True
has_vest = False

if has_helmet:
    print("√ 헬멧 착용")
if has_vest:
    print("√ 조끼 착용")

score = int(input("점수를 입력하세요: "))
if score >= 70:
    print(f"⚠ 위험 {score}")