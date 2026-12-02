camera_id = "CAM03"
worker_id = "W2026045"
new_id = "X" + worker_id[1:]

print(new_id)
print(camera_id[0],camera_id[1],camera_id[2])
print(camera_id[-2],camera_id[-1])
print(worker_id[-3:])
print(worker_id[::-1])

print("-" * 20)
ts = "2026-04-30 09:15:23"

print("연:", ts[0:4])  #2026
print("월:", ts[5:7])  #04
print("일:", ts[8:10])  #30
print("시:", ts[11:13])  #09
print("분:", ts[14:16])  #15
print("초:", ts[17:19])  #23

o = "VISIONAI"



