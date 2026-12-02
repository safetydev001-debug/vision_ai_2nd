#입력받기
name = input("작업자 이름: ").strip()
helmet = input("안전모 착용? (y/n): ").strip().lower() == "y"
zone = input("작업 구역: ").strip()

#고위험구역
high_zones = ["고소작업장", "크레인 하부"]

#출력문
if not name: 
	print("⚠️ 이름 없음")
elif helmet:
	print(f"✅ {name} 착용 - 진입 허용")
elif zone in high_zones:
	print(f"🚨{name} 고위험 구역 미착용")
else:
	print(f"⚠️ {name} 미착용 - 착용 후 진입하시오")

 