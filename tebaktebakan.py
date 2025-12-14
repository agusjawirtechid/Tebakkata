import requests
import time
from colorama import Fore
import random

kesempatan = 3
endpoint = "https://api.deline.web.id/game/tebakkata"
data = requests.get(endpoint, headers={"User-Agent": "curl"}).json()
soal = data.get("result")
jawaban = soal.get("jawaban").lower()

clue = random.sample(range(len(jawaban)), 3)
hasil_clue = ""
for i, huruf in enumerate(jawaban):
  if i in clue:
    hasil_clue += huruf
  else:
    hasil_clue += '*'

print(Fore.YELLOW + "===============================")
print('       game tebak kata          ')
print("===============================")
siap = input("apakah kamu siap? y/n ")

while kesempatan:
  if siap == "y":
    print(Fore.LIGHTGREEN_EX + 'soal: ', soal.get("soal"))
    print(Fore.LIGHTBLUE_EX + f"clue {hasil_clue}")
    jawab = input("masukan jawaban: ").lower()
    if jawab == jawaban:
      print(Fore.YELLOW + "benar, selamat yaaaaaaaaaaaaaaaa")
      break
    elif jawab != jawaban:
      kesempatan -= 1
      print(Fore.LIGHTRED_EX + f"salah, sisa {kesempatan} kesempatan")
      print(" ")
    if kesempatan == 0:
      print(f"kesempatan habis, jawabannnya {jawaban}")