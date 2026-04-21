import os
########################## Zadanie 1 #########################
## Utwórz funkcję która będzie zmieniała bieżący katalog dyskowy na inny wskazany przez
## użytkownika (nazwa ścieżki do katalogu to argument wejściowy funkcji)
## oraz będzie wyświetlała zawartość wskazanego przez użytkownika katalogu.

def change(path):
    os.chdir(path)
    print(os.listdir())

# path = input("Podaj sciezke: ")
# change(path)


########################## Zadanie 2 #########################
## Korzystając z utworzonej funkcji napisz funkcję która będzie zmieniała bieżący katalog
## dyskowy na inny wskazany przez użytkownika oraz będzie wyświetlała zawartość wskazanego przez
## użytkownika katalogu.
## Przetestuj działanie programu dla natepującego przypadku:
## program działa tylko wówczas gdy użytkownik odpowie "yes" na pytanie:
## "Czy mam zmienić katalog?", zastosuj pętle while True(zmuś użytkownika :) do wpisania "yes")

def func():
    while True:
        answer = input("Czy mam zmienić katalog?")

        if answer == "yes":
            path = input("Podaj sciezke: ")
            change(path)
            break
        else:
            print("Wpisz 'yes' ")

# func()

########################## Zadanie 3 #######################
## W swoim folderze roboczym (w którym masz plik programu) utworz folder o nazwie Dokument,
## do w/w folderu przekopiuj lub utwórz 3 dowolne pliki z rozszerzeniem *.doc np. (Lab1.doc, Lab2.doc, Lab3.doc)
## następnie wykonaj następujące zadania:
## a) korzystając z instrukcji Pythona wyświetl wszystkie pliki znajdujące się folderze roboczym
## b) korzystając z metod Pythona i (pętli lub funkcji filter) wyświetl tylko pliki z rozszerzeniem *.doc znajdujące się folderze roboczym


# os.chdir("Dokument")
# files = os.listdir()
# print(files)
# for file in files:
#     if fnmatch.fnmatch(file, "*.doc"):
#         print(file)



########################## Zadanie 4 #######################
## Korzystając wyłącznie z metod Pythona, utworz w swoim folderze 2 katalogi:
## StudentDoc, StudentObrazy, do w/w folderów zapisz w każdym z nich 2 dowolne
## pliki odpowiednio tekstowe i graficzne, a następnie wyświetl zawartość poszczególnych
## folderów podaj rozmiar każdego pliku

# os.makedirs("StudentDoc", exist_ok=True)
# os.makedirs("StudentObrazy", exist_ok=True)
#
# txtFiles = ["a.txt", "b.txt"]
# imgFiles = ["a.png", "b.png"]
#
# def createFiles(folderName, files):
#     for file in files:
#         path = os.path.join(folderName,file)
#         with open(path, "w",encoding="utf-8") as f:
#             f.close()
#
# createFiles("StudentDoc", txtFiles)
# createFiles("StudentObrazy", imgFiles)
#
# print(os.listdir("StudentDoc"))
# print(os.listdir("StudentObrazy"))
#
# def fileSize(folderName, files):
#     for file in files:
#         path = os.path.join(folderName,file)
#         print(f"{file} = {os.path.getsize(path)}")
#
# fileSize("StudentDoc", txtFiles)
# fileSize("StudentObrazy", imgFiles)



########################## Zadanie 5 #######################
## Korzystając wyłącznie z metod Pythona, utworz w swoim folderze katalog,
## a następnie zmień nazwę katalogu na inną, dowolną.

# os.makedirs("folderA", exist_ok=True)
# os.rename("folderA","folderB")

########################## Zadanie 6 ########################
# # Utwórz trzy listy, zapisz, usuń a następnie odczytaj z pliku listy, użyj pickle

# import pickle
#
# list1 = ["a","b","c"]
# list2 = [0,1,2]
# list3 = [True,False,None]
#
# with open("file.txt", "wb") as f:
#     pickle.dump(list1, f)
#     pickle.dump(list2, f)
#     pickle.dump(list3, f)
#     f.close()
#
# del list1
# del list2
# del list3
#
# if os.path.exists("file.txt"):
#     with open("file.txt", "rb") as f:
#         newList1 = pickle.load(f)
#         newList2 = pickle.load(f)
#         newList3 = pickle.load(f)
#         f.close()
#
#     print("L1: ", newList1)
#     print("L2: ", newList2)
#     print("L3: ", newList3)
# else:
#     print("error")

########################## Zadanie 7 ########################
## Zapisz do pliku liczbę 123456789, spakuj, rozpakuj dane
## Sprawdź w dokumentacji pakietu struct typ danej
## https://docs.python.org/3/library/struct.html

# x = 123456789
#
# packed = struct.pack('i', x)
# print(x)
# print(packed)
# with open("file2.txt", "wb") as f:
#     f.write(packed)
#     f.close()
#
# with open("file2.txt", "rb") as f:
#     data = f.read()
#     f.close()
#
# unpacked = struct.unpack('i', data)[0]
# print(unpacked)

########################## Zadanie 9 #########################
## Utwórz i zapisz do folderu 5 dowolnych plików tekstowych z dowolnym tekstem
##(więcej niż 5 zdań), możesz tez skopiować dowolny tekst.
## Nazwy plików: Tekst1ID_ABC, Tekst2ID_405.txt, Tekst3ID_607.txt, Tekst4ID_ABC.txt, Tekst5ID_DEF.txt
## Uwaga: pisząc program przyjmij założenie, że masz takich nazw plików w folderze tysiące,
## program ma działać niezależnie od liczby plików w folderze
## Utwórz funkcję która:
## a) odczyta z folderu nazwy wszystkich plików
## b) dla plików zakończonych ciągiem znaków 'ABC' wyznacz liczbę wyrazów złożonych z conajmnie 3 liter.
## Utwórz dodatkowową funkcję która wykorzystując poprzednią funkcję sprawdzi:
## a) ile plików zawiera w identyfikatorze ID liczbę 0
## b) dla wszystkich plików które w nazwie nie mają liczby 0
##    wyznaczy liczbę słów
## c) dla plików zakończonych ciągiem znaków 'ABC' wyznacz liczbę wyrazów złożonych z conajmnie 3 liter.

# def createFiles(files):
#     text = (
#             "To jest pierwsze zdanie w pliku. \n"
#             "To jest drugie zdanie w pliku. \n"
#             "To jest trzecie zdanie w pliku. \n"
#             "To jest czwarte zdanie w pliku. \n"
#             "To jest piąte zdanie w pliku. \n"
#             "To jest szóste zdanie w pliku. \n"
#     )
#
#     for file in files:
#         path = os.path.join("task9", file)
#         with open(path, "w", encoding="utf-8") as f:
#             f.write(text)
#             f.close()
#
# def func():
#     files = os.listdir("task9")
#     wordsList = []
#     for file in files:
#         print(file)
#         name = file.split('.')[0]
#         if name.endswith("ABC"):
#             path = os.path.join("task9", file)
#             with open(path, "r", encoding="utf-8") as f:
#                 text = f.read()
#                 words = text.split()
#                 counter = 0
#                 for word in words:
#                     if len(word.strip(".,!?")) > 3:
#                         counter += 1
#                         wordsList.append(word)
#                 print(counter)
#                 f.close()
#     return wordsList
#
# def func2():
#     wordsList = func()
#     files = os.listdir("task9")
#     counter = 0
#     for file in files:
#         if "0" in file:
#             counter += 1
#         else:
#             path = os.path.join("task9", file)
#             with open(path, "r", encoding="utf-8") as f:
#                 text = f.read()
#                 words = text.split()
#                 print(f"Tyle słow w pliku {file}: ",len(words))
#                 f.close()
#     print("tyle plików z 0 w nazwie: ", counter)
#     print("tyle słow >3 w plikach z koncówką abc: ", len(wordsList))
#
#
#
# os.makedirs("task9",exist_ok=True)
# files = ["Tekst1ID_ABC.txt", "Tekst2ID_405.txt", "Tekst3ID_607.txt", "Tekst4ID_ABC.txt", "Tekst5ID_DEF.txt"]
# createFiles(files)
# func()
# func2()

