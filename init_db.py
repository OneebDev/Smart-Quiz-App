# This file is no longer needed - we're using Firebase Firestore instead of SQLite
# All questions and categories are now managed through the Admin Panel

# import sqlite3

# def init_db():
#     conn = sqlite3.connect('database.db')
#     cursor = conn.cursor()
    
#     # Drop existing tables to refresh schema
#     cursor.execute('DROP TABLE IF EXISTS questions')
#     cursor.execute('DROP TABLE IF EXISTS scores')
    
#     # Create questions table with category
#     cursor.execute('''
#     CREATE TABLE questions (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         category TEXT NOT NULL,
#         question TEXT NOT NULL,
#         option_a TEXT NOT NULL,
#         option_b TEXT NOT NULL,
#         option_c TEXT NOT NULL,
#         option_d TEXT NOT NULL,
#         correct_answer TEXT NOT NULL
#     )
#     ''')
    
#     # Create scores table
#     cursor.execute('''
#     CREATE TABLE scores (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id TEXT NOT NULL,
#         category TEXT NOT NULL,
#         score INTEGER NOT NULL,
#         total INTEGER NOT NULL,
#         timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
#     )
#     ''')
    
#     # Sample questions for 5 categories (5 each)
#     sample_questions = [
#         # ... (all sample questions commented out)
#     ]
    
#     cursor.executemany('''
#     INSERT INTO questions (category, question, option_a, option_b, option_c, option_d, correct_answer)
#     VALUES (?, ?, ?, ?, ?, ?, ?)
#     ''', sample_questions)
    
#     conn.commit()
#     conn.close()
#     print("Database refreshed with 5 categories and scores table.")

# if __name__ == '__main__':
#     init_db()

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Drop existing tables to refresh schema
    cursor.execute('DROP TABLE IF EXISTS questions')
    cursor.execute('DROP TABLE IF EXISTS scores')
    
    # Create questions table with category
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        option_a TEXT NOT NULL,
        option_b TEXT NOT NULL,
        option_c TEXT NOT NULL,
        option_d TEXT NOT NULL,
        correct_answer TEXT NOT NULL,
        category TEXT NOT NULL
    )
    ''')
    
    # Create scores table for the score card feature
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT NOT NULL,
        score INTEGER NOT NULL,
        total INTEGER NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Seed questions for 5 categories
    questions = [
        # Python
        ("What is the correct syntax to output 'Hello World' in Python?", "print('Hello World')", "echo('Hello World')", "p('Hello World')", "printf('Hello World')", "a", "Python"),
        ("Which one is NOT a legal variable name?", "my-var", "_myvar", "my_var", "myVar", "a", "Python"),
        ("How do you create a function in Python?", "def myFunction():", "create myFunction():", "function myFunction():", "func myFunctionValue():", "a", "Python"),
        ("Which operator is used to multiply numbers?", "+", "-", "*", "/", "c", "Python"),
        ("Which collection is ordered, changeable, and allows duplicate members?", "SET", "DICTIONARY", "LIST", "TUPLE", "c", "Python"),
        
        # General Knowledge
        ("Which is the largest country in the world by land area?", "Canada", "USA", "Russia", "China", "c", "General Knowledge"),
        ("What is the name of the longest river in the world?", "Amazon", "Nile", "Mississippi", "Yangtze", "b", "General Knowledge"),
        ("Which country is also known as the Land of the Rising Sun?", "China", "Japan", "South Korea", "Thailand", "b", "General Knowledge"),
        ("How many continents are there on Earth?", "5", "6", "7", "8", "c", "General Knowledge"),
        ("Which is the smallest country in the world?", "Monaco", "Malta", "Vatican City", "San Marino", "c", "General Knowledge"),

        # Science
        ("What is the chemical symbol for Gold?", "Ag", "Au", "Fe", "Pb", "b", "Science"),
        ("What planet is known as the 'Blue Planet'?", "Mars", "Venus", "Earth", "Neptune", "c", "Science"),
        ("What gas do plants absorb during photosynthesis?", "Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen", "c", "Science"),
        ("What is the hardest natural substance on Earth?", "Gold", "Iron", "Diamond", "Graphite", "c", "Science"),
        ("Who proposed the theory of relativity?", "Newton", "Einstein", "Galileo", "Hawking", "b", "Science"),

        # History
        ("Who was the first President of the United States?", "Abraham Lincoln", "Thomas Jefferson", "George Washington", "John Adams", "c", "History"),
        ("In which year did World War II end?", "1943", "1944", "1945", "1946", "c", "History"),
        ("Who discovered America in 1492?", "Vasco da Gama", "Columbus", "Magellan", "James Cook", "b", "History"),
        ("What was the name of the Egyptian queen who teamed up with Mark Antony?", "Nefertiti", "Cleopatra", "Hatshepsut", "Isis", "b", "History"),
        ("Which wall was demolished in 1989?", "Great Wall of China", "Berlin Wall", "Hadrian's Wall", "Western Wall", "b", "History"),

        # Math
        ("What is the square root of 144?", "10", "11", "12", "14", "c", "Math"),
        ("What is 7 multiplied by 8?", "54", "56", "62", "64", "b", "Math"),
        ("What is the value of Pi (to two decimal places)?", "3.12", "3.14", "3.16", "3.18", "b", "Math"),
        ("If a triangle has angles 90° and 45°, what is the third angle?", "35°", "45°", "55°", "65°", "b", "Math"),
        ("What is 15% of 200?", "20", "25", "30", "35", "c", "Math")
    ]
    
    cursor.executemany('''
    INSERT INTO questions (question, option_a, option_b, option_c, option_d, correct_answer, category)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', questions)
    
    conn.commit()
    conn.close()
    print("Database refreshed with 5 categories and scores table.")

if __name__ == '__main__':
    init_db()
