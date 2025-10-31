# main.py
from database import RobotRepairDB

def main():
    db = RobotRepairDB()

    while True:
        print("\n🔧 Система учёта ремонта роботов")
        print("1. Добавить робота")
        print("2. Просмотреть всех роботов")
        print("3. Обновить данные робота")
        print("4. Удалить робота")
        print("5. Зарегистрировать ремонт")
        print("6. Просмотреть ремонты робота")
        print("7. Обновить статус ремонта")
        print("8. Удалить запись о ремонте")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            name = input("Имя робота: ")
            model = input("Модель: ")
            rid = db.add_robot(name, model)
            if rid:
                print(f"✅ Робот добавлен с ID: {rid}")

        elif choice == "2":
            robots = db.get_all_robots()
            if robots:
                for r in robots:
                    print(f"ID: {r[0]}, Имя: {r[1]}, Модель: {r[2]}, Статус: {r[3]}")
            else:
                print("📭 Нет роботов в базе.")

        elif choice == "3":
            robot_id = int(input("ID робота: "))
            name = input("Новое имя (оставьте пустым, если не менять): ") or None
            model = input("Новая модель (оставьте пустым): ") or None
            status = input("Новый статус (active/inactive): ") or None
            if db.update_robot(robot_id, name, model, status):
                print("✅ Робот обновлён.")
            else:
                print("❌ Не удалось обновить робота.")

        elif choice == "4":
            robot_id = int(input("ID робота для удаления: "))
            if db.delete_robot(robot_id):
                print("🗑️ Робот удалён.")
            else:
                print("❌ Робот не найден.")

        elif choice == "5":
            robot_id = int(input("ID робота: "))
            location = input("Место ремонта: ")
            issue = input("Описание проблемы: ")
            rid = db.add_repair(robot_id, location, issue)
            if rid:
                print(f"✅ Ремонт зарегистрирован с ID: {rid}")
            else:
                print("❌ Ошибка при регистрации ремонта.")

        elif choice == "6":
            robot_id = int(input("ID робота: "))
            repairs = db.get_repairs_by_robot(robot_id)
            if repairs:
                for r in repairs:
                    print(f"ID: {r[0]}, Место: {r[2]}, Проблема: {r[3]}, Дата: {r[4]}, Статус: {r[5]}")
            else:
                print("📭 У этого робота нет ремонтов.")

        elif choice == "7":
            repair_id = int(input("ID ремонта: "))
            status = input("Новый статус (pending/completed/cancelled): ")
            if db.update_repair_status(repair_id, status):
                print("✅ Статус обновлён.")
            else:
                print("❌ Не удалось обновить статус.")

        elif choice == "8":
            repair_id = int(input("ID ремонта для удаления: "))
            if db.delete_repair(repair_id):
                print("🗑️ Запись о ремонте удалена.")
            else:
                print("❌ Ремонт не найден.")

        elif choice == "0":
            print("👋 До свидания!")
            break

        else:
            print("⚠️ Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()