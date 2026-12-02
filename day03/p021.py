#알림 메시지 생성기
score = int(input("위험 점수: "))

if score >=90: 
    grade, icon = "매우 위험", "🚨"
elif score >=70: 
    grade, icon = "위험", "🔴"
elif score >=50: 
    grade, icon = "주의", "🟡"
else: grade, icon = "정상", "⚪"

print(f"{icon} {grade} ({score}점)")
