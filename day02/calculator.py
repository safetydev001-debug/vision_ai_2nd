ppe_score = 30
training_score = 25
accident_score = 20
compliance = 15
bonus = 10

print("=" * 30)
print("STEP 1. 항목별 점수")
print(f"PPE 점수: {ppe_score}")
print(f"Training 점수: {training_score}")
print(f"Accident 점수: {accident_score}")
print(f"Compliance 점수: {compliance}")
print(f"Bonus 점수: {bonus}")
print("=" * 30)

total = ppe_score + training_score + accident_score + compliance + bonus
average = total / 5
max_score = 100
percent = (total / max_score) * 100
print(f"Total: {total}")



print("=" * 30)
print("STEP 2. 점수계산")
print(f"총점: {total}")
print(f"평균: {average}")
print(f"백분율: {percent}%")
print("=" * 30)

ppe_weight = 1.5
training_weight = 1.2

wight_ppe = ppe_score * ppe_weight
weight_training = training_score * training_weight

weight_total = wight_ppe + weight_training + accident_score + compliance + bonus

print(f"가중치 총점: {weight_total}")

print("=" * 30)


DANGER = 70
WARN = 50
SAFE = 30

score = 65

is_danger = score >= DANGER
is_warn = score >= WARN
is_safe = score <= SAFE

print("위험 여부:", is_danger)
print("주의 이상:", is_warn)
print("안전:", is_safe)
print("is_danger 의 자료형: ", type(is_danger))

print("=" * 30)
print("STEP 3. 작업자 3명 점수 비교")

alice = 65
bob = 82
charlie = 41

print("Alice > Bob:", alice > bob)
print("Bob > Charlie:", bob > charlie)
print("Alice == Charlie:", alice == charlie)

print("Alice 범위:", 0 <= alice <= 100)
print("Bob 범위:", 0 <= bob <= 100)
print("Charlie 범위:", 0 <= charlie <= 100)
print("=" * 30)
