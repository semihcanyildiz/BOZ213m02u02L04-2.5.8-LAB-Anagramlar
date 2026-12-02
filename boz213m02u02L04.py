#m02u02L03 (Anagram)
str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")

# Bosluklari kaldir ve tum harfleri buyuk harfe cevir
str_1 = str_1.replace(" ", "").upper()
str_2 = str_2.replace(" ", "").upper()

# Listeye donustur
liste_1 = list(str_1)
liste_2 = list(str_2)

# Listeyi sirala
liste_1.sort()
liste_2.sort()

# Listenin ogelerini string olarak birlestir
str_1 = "".join(liste_1)
str_2 = "".join(liste_2)

# Bos degilse ve esitse anagramdir
if str_1 != "" and str_1 == str_2:
    print("Anagram")
else:
    print("Anagram değil...")
