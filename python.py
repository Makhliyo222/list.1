ismlar = ['Xosiyat', 'Dilnura', 'Nasiba']
print("Salom " + ismlar[0] + " ishlaring yaxshimi?!")
print(f"{ismlar[2]} va {ismlar[1]} sizlarda nima gaplar?")

sonlar = [45, 0.2, 234, 45.6, -23, 98]
#         0    1    2    3     4    5

sonlar[0] = sonlar[0]+sonlar[1]
print(sonlar)

friends = []
friends.append('Ziyoda')
friends.append('Xosiyat')
friends.append('Nasiba')
friends.append('Dilnura')
friends.append('Diyora')
print(friends)

friends.remove('Ziyoda')
friends.remove('Dilnura')
print(friends)

friends.append('sabina')
friends.insert(0, 'Gulhayo')
friends.insert(2, 'Sabina')
print(friends)

mehmonlar = []
mehmonlar.append(friends.pop(3))
mehmonlar.append(friends.pop(-1))
mehmonlar.append(friends.pop(0))
print(mehmonlar)


