#작업자 상태

helmet_on = True 
boots_on = True
vest_on = False

score=80
start = int(input("작업 시작 시각: "))
end = int(input("작업 종료 시각: "))
hour = end - start
print(f"작업시간: {hour} 시간")

#단계별 조건 평가
all_ppe = helmet_on and boots_on and vest_on
any_off = (not helmet_on) or (not boots_on) or (not vest_on)
in_time = 9 <= hour <= 18
in_score = 0 <= score <= 100

can_work = all_ppe and (not any_off) and in_time and in_score

print("모두 착용?", all_ppe)
print("일부 미착용?", any_off)
print("시간외?:",in_time)
print("작업 가능 여부: ", can_work)

