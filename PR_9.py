import os

print("==Каталог информационной системы библеотеки==")

index = 0

# with open("book2.txt", "w", encoding = "utf-8") as f:
#     f.write("")

if os.path.exists("book2.txt"):
    with open("book2.txt", "r", encoding = "utf-8") as file:
        c = file.read()
        index = c.count("id: ")
else:
    index = 0



while True:
    print("\nМеню: \n 1 — Показать все книги \n 2 — Добавить книгу \n 3 — Найти по фрагменту названия или автора \n 4 — Изменить книгу \n 5 — Удалить книгу \n 6 — Выдать экземпляры \n 7 — Принять возврат \n 8 — Статистика: наименований, всего экземпляров, выдано, свободно \n 9 — Выход")
    a = int(input("Ваш выбор(Ввести цифру): "))
    if a == 1:
        with open("book2.txt", "r", encoding = "utf-8") as file:
            allb = file.read()
            print(allb)
    
    elif a == 2:
        nameb = input("Введите название книги: ")
        nameb = nameb.title()
        ownerb = input("Введите ФИО автора книги: ")
        ownerb = ownerb.title()
        while True:
            year = int(input("Введите год издания книги (4 цифры): "))
            if len(str(year)) == 4:
                if 1000 <= year < 2027:
                    yearb = year
                    break
                else:
                    print("Ошибка! Введён год не из промежутка от 1000 до 2026 года")
            else:
                print("Ошибка! Нужно ввести ровно 4 цифры.")

        while True:
            copiesbi = int(input("Введите количество экземпляров: "))
            if copiesbi >= 1:
                copiesb = copiesbi
                break
            else:
                print("Ошибка! Такого количества книг не может быть")

        while True:
            issuedbi = int(input("Введите количество выданных книг: "))
            if issuedbi >= 0:
                issuedb = issuedbi
                break
            else:
                print("Ошибка! Такого количества книг не может быть")
        if os.path.exists("book2.txt"):
            with open("book2.txt", "r", encoding = "utf-8") as file:
                c = file.read()
                index = c.count("id: ")
        else:
            index = 0
        index += 1
        with open("book2.txt", "a", encoding = "utf-8") as file:
            file.write(f"id: {index}. Книга: {nameb} \n Автор: {ownerb} \n Год издания: {yearb} \n Количество экземпляров: {copiesb} \n Количество выданных экземпляров: {issuedb}\n")
    
    elif a == 3:
        pass
    
    elif a == 4:
        print("Что изменить? \n 1 - Название книги \n 2 - Автора \n 3 - Год издания \n 4 - Количество экземпляров \n 5 - Количество выданных книг")
        a4rename = int(input("Ваш выбор: "))
        
        if a4rename == 1:
            sindex = input("Введите индекс книги: ")
            with open("book2.txt", "r", encoding="utf-8") as file:
                rnameb = file.readlines()
            found = False
            for i, line in enumerate(rnameb):
                if line.startswith(f"id: {sindex}."):
                    found = True
                    new_name = input("Введите новое название книги: ").title()
                    rnameb[i] = f"id: {sindex}. Книга: {new_name} \n"
                    break

            if found:
                with open("book2.txt", "w", encoding="utf-8") as file:
                    file.writelines(rnameb)
                print("Название книги успешно обновлено!")
            else:
                print("Ошибка! Книга не найдена")
       
        elif a4rename == 2:
            sindex = input("Введите индекс книги: ")
            with open("book2.txt", "r", encoding="utf-8") as file:
                rnameb = file.readlines()

            found = False
            for i, line in enumerate(rnameb):
                if line.startswith(f"id: {sindex}."):
                    found = True
                    new_owner = input("Введите новое ФИО автора: ").title()
                    rnameb[i + 1] = f" Автор: {new_owner} \n"
                    break

            if found:
                with open("book2.txt", "w", encoding="utf-8") as file:
                    file.writelines(rnameb)
                print("ФИО автора изменено!")
            else:
                print("Ошибка! Книга не найдена")

        elif a4rename == 3:
            sindex = input("Введите индекс книги: ")
            with open("book2.txt", "r", encoding="utf-8") as file:
                rnameb = file.readlines()

            found = False
            for i, line in enumerate(rnameb):
                if line.startswith(f"id: {sindex}."):
                    found = True
                    while True:
                        year = int(input("Введите год издания книги (4 цифры): "))
                        if len(str(year)) == 4:
                            if 1000 <= year < 2027:
                                yearb = year
                                break
                            else:
                                print("Ошибка! Введён год не из промежутка от 1000 до 2026 года")
                        else:
                            print("Ошибка! Нужно ввести ровно 4 цифры.")
                    rnameb[i + 2] = f" Год издания: {yearb} \n"

            if found:
                with open("book2.txt", "w", encoding="utf-8") as file:
                    file.writelines(rnameb)
                print("Год издания книги изменён!")
            else:
                print("Ошибка! Год не изменён")

        elif a4rename == 4:
            sindex = input("Введите индекс книги: ")
            with open("book2.txt", "r", encoding="utf-8") as file:
                rnameb = file.readlines()

            found = False
            for i, line in enumerate(rnameb):
                if line.startswith(f"id: {sindex}."):
                    found = True
                    new_copies = input("Введите новое количество экземпляров: ")
                    rnameb[i + 3] = f" Количество экземпляров: {new_copies} \n"
                    break

            if found:
                with open("book2.txt", "w", encoding="utf-8") as file:
                    file.writelines(rnameb)
                print("Количество экземпляров изменненно")
            else:
                print("Ошибка! Количество экземпляров не изменненно")
        
        elif a4rename == 5:
            # Изменение количества выданных книг
            sindex = input("Введите индекс книги: ")
            with open("book2.txt", "r", encoding="utf-8") as file:
                rnameb = file.readlines()

            found = False
            for i, line in enumerate(rnameb):
                if line.startswith(f"id: {sindex}."):
                    found = True
                    new_issued = input("Введите новое количество выданных экземпляров: ")
                    rnameb[i + 4] = f" Количество выданных экземпляров: {new_issued}"
                    break

            if found:
                with open("book2.txt", "w", encoding="utf-8") as file:
                    file.writelines(rnameb)
                print("Количество выданных экземпляров изменнено")
            else:
                print("Ошибка! Количество выданных экземпляров не изменненно")
            

    elif a == 5:
        sindex = input("Введите индекс книги: ")
        with open("book2.txt", "r", encoding="utf-8") as file:
            rnameb = file.readlines()

        found = False
        for i, line in enumerate(rnameb):
            if line.startswith(f"id: {sindex}."):
                found = True
                rnameb[i : i + 5] = ""
                break

        if found:
            new_id = 1
            for i, line in enumerate(rnameb):
                if line.startswith("id: "):
                    book_name = line.split(".", 1)[1]
                    rnameb[i] = f"id: {new_id}.{book_name}"
                    new_id += 1
            with open("book2.txt", "w", encoding="utf-8") as file:
                file.writelines(rnameb)
            print("Книга удаленна")
        else:
            print("Книга не удаленна")


    elif a == 6:
        sindex = input("Введите индекс книги: ")
        with open("book2.txt", "r", encoding="utf-8") as file:
            rnameb = file.readlines()
        outcopies = int(input("Сколько выдать экземпляров(ввести число): "))
        found = False
        for i, line in enumerate(rnameb):
            if line.startswith(f"id: {sindex}."):
                if int(rnameb[i + 3].split(":", 1)[1]) != 0:
                    if 0 < outcopies <= int(rnameb[i+3].split(":", 1)[1]):
                        found = True
                        spisok = rnameb[i + 3].split()
                        chislo = int(spisok[2]) - outcopies

                        spisok = rnameb[i + 4].split()
                        chisloissued = int(spisok[3]) + outcopies

                        rnameb[i + 3] = f" Количество экземпляров: {chislo} \n"
                        rnameb[i + 4] = f" Количество выданных экземпляров: {chisloissued}"
                        break
                    else:
                        print("Ошибка! Количество экземпляров на выдачу не верное")    
                else:
                    print("Ошибка! Все книги выданы")
        if found:
            with open("book2.txt", "w", encoding="utf-8") as file:
                file.writelines(rnameb)
            print(f"Экземпляры книги выданы, в количестве {outcopies}")
        else:
            print("Ошибка! Экземпляры книги не выданы")
    

    elif a == 7:
        sindex = input("Введите индекс книги: ")
        with open("book2.txt", "r", encoding="utf-8") as file:
            rnameb = file.readlines()
        intissued = int(input("Сколько принять возврата экземпляров(ввести число): "))
                
        found = False
        
        for i, line in enumerate(rnameb):
            if line.startswith(f"id: {sindex}."):
                if int(rnameb[i + 4].split(":", 1)[1]) != 0:
                    if  int(rnameb[i + 4].split(":", 1)[1]) >= intissued > 0:
                        found = True
                        spisok = rnameb[i + 4].split()
                        chislo = int(spisok[3]) - intissued
                        spisok = rnameb[i + 3].split()
                        chislocopies = int(spisok[2]) + intissued
                    
                        rnameb[i + 3] = f" Количество экземпляров: {chislocopies} \n"
                        rnameb[i + 4] = f" Количество выданных экземпляров: {chislo}"
                        break
                    else:
                        print("Ошибка! Количество возврата неверное")
                else:
                    print("Ошибка! Ни одна книга не выдана")
        
        if found:
            with open("book2.txt", "w", encoding="utf-8") as file:
                file.writelines(rnameb)
            print(f"Экземпляры книги приняты, в количестве {intissued}")
        else:
            print("Ошибка! Экземпляры книги не приняты")
        

    elif a == 8:
        pass
    elif a == 9:
        break
    elif a == 10:
        with open("book2.txt", "w", encoding = "utf-8") as f:
            f.write("")




