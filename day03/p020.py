name = input("이름: ").strip()
has_id = input("출입증? ") =="y"
hour = int(input("시각: "))

allowed = ["김안전", "이작업", "박관리"]
denial = ""

if name not in allowed:
    denial = "미등록 작업자"
else:
    reasons =[]
    if not has_id:
        reasons.append("출입증 없음")
    if not (6 <= hour < 22):
        reasons.append("야간")
    denial = " / ".join(reasons)

print("❌" + denial if denial else "✅ 허가")


# if name not in allowed: denial = "미등록 작업자"
# elif not has_id: denial = denial + "출입증 없음"
# elif not (6 <= hour < 22): denial = denial + "야간"
# print("❌" + denial if denial else "✅ 허가")
