import aiosqlite
from datetime import datetime, timedelta

DB_NAME = "bot.db"

async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                shuffle_username TEXT,
                status TEXT DEFAULT 'pending',
                premium_until TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );
            
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                payment_id TEXT,
                amount REAL,
                currency TEXT,
                status TEXT,
                type TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );
            
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT, -- free or premium
                image_path TEXT,
                description TEXT,
                vip_link TEXT,
                price REAL DEFAULT 29.0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );
        """)
        await db.commit()

async def get_user(user_id: int):
    async with aiosqlite.connect(DB_NAME) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,)) as cursor:
            row = await cursor.fetchone()
            return dict(row) if row else None

async def add_or_update_user(user_id: int, username: str, shuffle_username: str = None, status: str = "pending"):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
            INSERT INTO users (user_id, username, shuffle_username, status)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET 
            username = excluded.username,
            shuffle_username = excluded.shuffle_username,
            status = excluded.status
        """, (user_id, username, shuffle_username, status))
        await db.commit()

async def update_premium_access(user_id: int, days: int = 30):
    until = (datetime.now() + timedelta(days=days)).isoformat()
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("UPDATE users SET premium_until = ? WHERE user_id = ?", (until, user_id))
        await db.commit()
