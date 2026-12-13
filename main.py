
from datetime import datetime

print("BING REWARDS MISSION ASSISTANT")
print("==============================")

missions = [
    "Menyelesaikan pencarian Bing",
    "Membaca berita Microsoft Start",
    "Memeriksa misi harian Rewards"
]

print("Tanggal:", datetime.now().strftime("%d-%m-%Y"))
print("\nDAFTAR MISI:")

for i, mission in enumerate(missions, 1):
    print(f"{i}. {mission}")

print("\nSemangat mengumpulkan poin Rewards!")
