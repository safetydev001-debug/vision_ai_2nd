# match_case.py
zone = input("작업자 (김안전/이작업/박관리) :")

match zone:
    case "김안전":
        print("A동으로 이동")
    case "이작업":
        print("B동으로 이동")
    case "박관리":
        print("현장사무실로 이동")
    case _:
        print("이동 중지")