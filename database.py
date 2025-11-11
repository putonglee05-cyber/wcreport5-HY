import psycopg2
from psycopg2.extras import RealDictCursor
import os
from datetime import datetime, timezone
import logging

logger = logging.getLogger(__name__)

def get_db_connection():
    """Create and return a database connection"""
    try:
        conn = psycopg2.connect(
            host=os.getenv('PGHOST'),
            database=os.getenv('PGDATABASE'),
            user=os.getenv('PGUSER'),
            password=os.getenv('PGPASSWORD'),
            port=os.getenv('PGPORT')
        )
        return conn
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        raise

def init_database():
    """Initialize database tables if they don't exist"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id VARCHAR(50) PRIMARY KEY,
                name VARCHAR(255),
                chat_id VARCHAR(50),
                chat_type VARCHAR(20),
                language VARCHAR(5) DEFAULT 'en',
                latitude REAL,
                longitude REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # User nicknames table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_nicknames (
                id SERIAL PRIMARY KEY,
                user_id VARCHAR(50) REFERENCES users(user_id),
                nickname VARCHAR(100),
                UNIQUE(user_id, nickname)
            )
        """)
        
        # Action logs table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS action_logs (
                id SERIAL PRIMARY KEY,
                timestamp TIMESTAMP NOT NULL,
                user_id VARCHAR(50) REFERENCES users(user_id),
                nickname VARCHAR(100),
                action VARCHAR(20),
                duration REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Fines table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS fines (
                id SERIAL PRIMARY KEY,
                timestamp TIMESTAMP NOT NULL,
                user_id VARCHAR(50) REFERENCES users(user_id),
                nickname VARCHAR(100),
                break_type VARCHAR(20),
                duration REAL,
                fine_amount REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create indexes
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_action_logs_user_id ON action_logs(user_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_action_logs_nickname ON action_logs(nickname)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_action_logs_timestamp ON action_logs(timestamp)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_fines_user_id ON fines(user_id)")
        
        conn.commit()
        logger.info("Database initialized successfully")
        
    except Exception as e:
        conn.rollback()
        logger.error(f"Database initialization failed: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def save_or_update_user(user_id, name):
    """Save or update user information"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO users (user_id, name, updated_at)
            VALUES (%s, %s, %s)
            ON CONFLICT (user_id) 
            DO UPDATE SET name = %s, updated_at = %s
        """, (user_id, name, datetime.now(timezone.utc), name, datetime.now(timezone.utc)))
        
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to save user: {e}")
    finally:
        cursor.close()
        conn.close()

def get_user_language(user_id):
    """Get user's preferred language"""
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute("SELECT language FROM users WHERE user_id = %s", (user_id,))
        result = cursor.fetchone()
        return result['language'] if result else 'en'
    finally:
        cursor.close()
        conn.close()

def set_user_language(user_id, language):
    """Set user's preferred language"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            UPDATE users SET language = %s, updated_at = %s
            WHERE user_id = %s
        """, (language, datetime.now(timezone.utc), user_id))
        
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to set user language: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def store_user_chat_id(user_id, chat_id, chat_type):
    """Store user's chat ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            UPDATE users SET chat_id = %s, chat_type = %s, updated_at = %s
            WHERE user_id = %s
        """, (chat_id, chat_type, datetime.now(timezone.utc), user_id))
        
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to store chat ID: {e}")
    finally:
        cursor.close()
        conn.close()

def get_user_chat_id(user_id):
    """Get user's chat ID"""
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute("SELECT chat_id, chat_type FROM users WHERE user_id = %s", (user_id,))
        result = cursor.fetchone()
        return dict(result) if result else None
    finally:
        cursor.close()
        conn.close()

def update_user_location(user_id, latitude, longitude):
    """Update user's location"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            UPDATE users SET latitude = %s, longitude = %s, updated_at = %s
            WHERE user_id = %s
        """, (latitude, longitude, datetime.now(timezone.utc), user_id))
        
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to update location: {e}")
    finally:
        cursor.close()
        conn.close()

def log_action(timestamp, user_id, nickname, action, duration=None):
    """Log an action to the database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO action_logs (timestamp, user_id, nickname, action, duration)
            VALUES (%s, %s, %s, %s, %s)
        """, (timestamp, user_id, nickname, action, duration))
        
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to log action: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def log_fine(timestamp, user_id, nickname, break_type, duration, fine_amount):
    """Log a fine to the database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO fines (timestamp, user_id, nickname, break_type, duration, fine_amount)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (timestamp, user_id, nickname, break_type, duration, fine_amount))
        
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to log fine: {e}")
    finally:
        cursor.close()
        conn.close()

def get_user_logs(user_id, nickname=None):
    """Get action logs for a user"""
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        if nickname:
            cursor.execute("""
                SELECT * FROM action_logs 
                WHERE user_id = %s AND nickname = %s 
                ORDER BY timestamp DESC
            """, (user_id, nickname))
        else:
            cursor.execute("""
                SELECT * FROM action_logs 
                WHERE user_id = %s 
                ORDER BY timestamp DESC
            """, (user_id,))
        
        return [dict(row) for row in cursor.fetchall()]
    finally:
        cursor.close()
        conn.close()

def get_all_current_logs():
    """Get all action logs ordered by timestamp"""
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute("SELECT * FROM action_logs ORDER BY timestamp")
        return [dict(row) for row in cursor.fetchall()]
    finally:
        cursor.close()
        conn.close()

def get_fines():
    """Get all fines"""
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute("SELECT * FROM fines ORDER BY timestamp DESC")
        return [dict(row) for row in cursor.fetchall()]
    finally:
        cursor.close()
        conn.close()

def clear_all_logs():
    """Clear all action logs"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("DELETE FROM action_logs")
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to clear logs: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def clear_user_logs(user_id, nickname=None):
    """Clear logs for a specific user or nickname"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        if nickname:
            cursor.execute("DELETE FROM action_logs WHERE user_id = %s AND nickname = %s", (user_id, nickname))
        else:
            cursor.execute("DELETE FROM action_logs WHERE user_id = %s", (user_id,))
        
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to clear user logs: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def save_user_nickname(user_id, nickname):
    """Save a user nickname"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO user_nicknames (user_id, nickname)
            VALUES (%s, %s)
            ON CONFLICT (user_id, nickname) DO NOTHING
        """, (user_id, nickname))
        
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to save nickname: {e}")
    finally:
        cursor.close()
        conn.close()

def get_user_nicknames(user_id):
    """Get all nicknames for a user"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT nickname FROM user_nicknames WHERE user_id = %s", (user_id,))
        nicknames = [row[0] for row in cursor.fetchall()]
        return nicknames if nicknames else []
    finally:
        cursor.close()
        conn.close()

def find_user_by_identifier(identifier):
    """Find user by ID or nickname"""
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        # Try by user_id first
        cursor.execute("SELECT * FROM users WHERE user_id = %s", (identifier,))
        result = cursor.fetchone()
        if result:
            return dict(result)
        
        # Try by nickname
        cursor.execute("""
            SELECT u.* FROM users u
            JOIN user_nicknames un ON u.user_id = un.user_id
            WHERE un.nickname = %s
            LIMIT 1
        """, (identifier,))
        result = cursor.fetchone()
        return dict(result) if result else None
    finally:
        cursor.close()
        conn.close()
