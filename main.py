import asyncio
from database import DatabaseConfig
from logic import Task,TaskManager


async def main():
    db = DatabaseConfig (
        user='postgres',
        password='Am.on$sh_op',
        db_name='task_tracker_db'
    )
    await db.connect()
    await db.create_table()
    task_manager = TaskManager(db)

    while True:
        print("""
    1. Добавить задачу
    2. Показать все задачи
    3. Найти задачу
    4. Отметить как выполненную
    5. Удалить задачу
    0. Выход
""")
        choice = input('Choose one: ')
        if choice == '1':
            title = input('Enter title: ')
            description = input('Enter description: ')
            await task_manager.add_task(title, description)

        elif choice == '2':
            await task_manager.get_all_tasks()

        elif choice == '3':
            title1 = int(input('Enter title by id: '))
            await task_manager.find_task(title1)
        
        elif choice == '4':
            task_id = int(input('Enter task id to mark as completed: '))
            await task_manager.completed(task_id)

        elif choice == '5':
            task_id = int(input('Enter task id to delete: '))
            await task_manager.delete_task(task_id)

        elif choice == '0':
            print('You logout!')
            break

            

            

if __name__ == '__main__':
    asyncio.run(main())
