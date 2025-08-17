from database import DatabaseConfig

class Task:
    
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.completed = False
        
    async def save(self, db:DatabaseConfig):
        async with db.pool.acquire() as conn:
            await conn.execute("""
        INSERT INTO tasks(title, description, completed)
        VALUES($1, $2, $3)
""", self.title, self.description, self.completed)
            


class TaskManager:
    def __init__(self, db:DatabaseConfig):
        self.db=db

    async def add_task(self, title, description):
        task = Task(title, description)
        await task.save(self.db)
        print('Task added! ')

    async def get_all_tasks(self):
        try:
            async with self.db.pool.acquire() as conn:
                all_tasks = await conn.fetch("""
                    SELECT * FROM tasks
                """)
                for i, task in enumerate(all_tasks, 1):
                    print(f"{i}. {task['title']} - {task['description']} - {task['completed']}")
        except Exception as e:
            print('Error:', e)

    async def find_task(self, task_t):
        try:
            async with self.db.pool.acquire() as conn:
                task = await conn.fetchrow("""
                    SELECT * FROM tasks WHERE id = $1
                """, task_t)
                if task:
                    print(f'{task['title']} - {task['description']} - {task['completed']}')
                else:
                    print('Task not found!')

        except Exception as e:
            print('Error:', e)

    async def completed(self, task_id):
        try:
            async with self.db.pool.acquire() as conn:
                await conn.execute("""
                    UPDATE tasks SET completed = TRUE WHERE id = $1
                """,task_id)
                print('Task comleted!')

        except Exception as e:
            print('ErRor',e)

    async def delete_task(self, task_id):
        try:
            async with self.db.pool.acquire() as conn:
                await conn.execute("""
                    DELETE FROM tasks WHERE id = $1
                """,task_id)
                print('Task deleted!')

        except Exception as e:
            print('Error:',e)