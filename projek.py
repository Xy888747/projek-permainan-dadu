'''
Hii jadi projek ini saya buat berdasarkan tutorial di youtube projek awalnya. link : https://www.youtube.com/watch?v=21FnnGKSRZo&list=PPSV&t=1114s,
ini semacam permainan lempar dadu yang bisa dimainkan maksimal 5 orang
dan minimal 2 orang, tidak ada batasan dalam melempar dadu.
pemain yang mendapatkan angka 1, skor pemain tersebut akan habis seluruhnya, dan giliran nya lempar habis, dilanjutkan dengan 
pemain berikutnya. tujuan permainan ini pemain harus mengumpulkan skor nya sampai 50 skor dan dia akan menang 


'''

import random


#membuat anggka acak untuk player  
def putaran():
    min_nilai = 1 
    max_nilai = 6
    perputaran = random.randint(min_nilai,max_nilai)
    return perputaran


# ini akan mengecek inputan user, apakah int atau str, dan memastikan inputan nya antara 2-5 
while True:
    players=input('Berapa pemain yg akan bermaian?(2-5): ')
    if players.isdigit():
        players=int(players)
        if 2 <= players <= 5:
            

            break
        else:
            print('Pemain harus terdiri dari 2-5 ')

    else:
        print('Ada yang salah, coba lagi!')

# kode untuk apakah player ingin lempar dadu atau tidak, dan memulai menghitung skor nya 

max_score = 50 
players_score = [0 for _ in range(players)]

while max(players_score) < max_score:

    for player_index in range(players): # akan memberikan pemain giliran dari jumlah pemain yg sudah ditentukan
        print(f'\nPlayer {player_index+1} yang akan memulai !! ')
        scor_sekarang = 0

        while True:
            perputaran = input("Kamu ingin melempar (y)?: ")
            if perputaran.lower() != "y": #mengecek apakah pemain ingin lanjut dengan cara mengecek input yang diberikan pemain(y)
                break
            

            nilai = putaran()
            
            if nilai == 1: # jika mendapatkan angka 1, skor habis
                print('Kamu mendapatkan angka 1!!, skor mu habis!!')
                scor_sekarang = 0
                break

            else:
                scor_sekarang += nilai #jika tidak, hasil lemparan akan ditambahkan ke dalam skor pemaian.
                print(f'Kamu mendapat angka: {nilai}')
            print(f'skor anda sekarang = {scor_sekarang}')
        players_score[player_index] += scor_sekarang #total dari skor pemain
        print(f'total skor anda saat ini {players_score[player_index]}')

    