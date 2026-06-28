# Create a new Python file called music_db.py
import sqlite3
# Connect to a new SQLite database called music.db
connection = sqlite3.connect("music.db")
cursor = connection.cursor()
print("connected to database!")
# Create two tables:
# artists with columns: id (primary key, autoincrement), name (text, not null), genre (text)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS artists (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        genre TEXT)""")
# albums with columns: id (primary key, autoincrement), title (text, not null), year (integer), artist_id (integer, foreign key referencing artists.id)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS albums (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        year INTEGER,
        artist_id INTEGER,
        FOREIGN KEY (artist_id) REFERENCES artists(id))
               """)
# Insert at least 3 artists and 5 albums (make sure some artists have multiple albums)
# cursor.execute("""
#    INSERT INTO artists(name, genre)
#    VALUES("Shakira", "Latin Pop"), ("Michal Jackson", "Pop"), ("Amr Diab", "Arabic Pop")""")
artists = [("Shakira", "Latin Pop"), ("Michal Jackson", "Pop"), ("Amr Diab", "Arabic Pop")]
# cursor.execute("""
#    INSERT INTO albums(title, year, artist_id)
#    VALUES("Thriller", 1982, 2),("Bad", 1987, 2),("Laudry Service", 2001, 1),("Nour El Ein", 1996, 3), ("Tamally Maak", 2000, 3)
#                """)
albums = [("Thriller", 1982, 2),("Bad", 1987, 2),("Laudry Service", 2001, 1),("Nour El Ein", 1996, 3), ("Tamally Maak", 2000, 3)]
cursor.executemany(
    "INSERT OR IGNORE INTO artists(name, genre) VALUES (?, ?)",
    artists
)
cursor.executemany(
    "INSERT OR IGNORE INTO albums(title, year, artist_id) VALUES (?, ?, ?)",albums
    )
connection.commit()
print("Data inserted successfully!")
# Query and print all albums along with a message showing which artist they belong to
# cursor.execute("SELECT* FROM albums")

cursor.execute("""
    SELECT albums.id, albums.title, albums.year, artists.name 
    FROM albums 
    INNER JOIN artists ON albums.artist_id = artists.id
""")
rows = cursor.fetchall()

print("\nAll albums:")
for row in rows:
    # row[0] = id, row[1] = title, row[2] = year, row[3] = artist name
    print(f"Album ID: {row[0]} | Title: '{row[1]}' ({row[2]}) -> Artist: {row[3]}")
# Close the connection
connection.close()
print("\nConnection closed")