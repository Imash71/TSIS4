import psycopg2
DB_NAME = "snake_db"
DB_USER = "postgres"
DB_PASSWORD = "12345"
DB_HOST = "localhost"
DB_PORT = "5432"

def connect():
   return psycopg2.connect(
       dbname=DB_NAME,
       user=DB_USER,
       password=DB_PASSWORD,
       host=DB_HOST,
       port=DB_PORT
   )

def init_db():
   conn = connect()
   cur = conn.cursor()
   cur.execute("""
   CREATE TABLE IF NOT EXISTS players (
       id SERIAL PRIMARY KEY,
       username VARCHAR(50) UNIQUE NOT NULL
   );
   """)
   cur.execute("""
   CREATE TABLE IF NOT EXISTS game_sessions (
       id SERIAL PRIMARY KEY,
       player_id INTEGER REFERENCES players(id),
       score INTEGER NOT NULL,
       level_reached INTEGER NOT NULL,
       played_at TIMESTAMP DEFAULT NOW()
   );
   """)
   conn.commit()
   conn.close()