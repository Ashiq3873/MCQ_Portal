from flask import Flask
from flask_pymongo import PyMongo

app = Flask(__name__)
app.config["MONGO_URI"] = "mongodb+srv://AshiqDE:Ashiqkkdi01@ashiqde.cepcb.mongodb.net/mcqdb?appName=AshiqDE&tls=true"
mongo = PyMongo(app)

questions = [
    {
        "question": "If a train travels at 60 km/h for 2 hours and then at 80 km/h for 3 hours, what is the average speed?",
        "options": ["68 km/h", "70 km/h", "72 km/h", "75 km/h"],
        "answer": "72 km/h"
    },
    {
        "question": "A man buys a shirt for $50 and sells it for $75. What is his profit percentage?",
        "options": ["40%", "50%", "60%", "75%"],
        "answer": "50%"
    },
    {
        "question": "If 5 workers can complete a task in 10 days, how many days will 10 workers take?",
        "options": ["2 days", "4 days", "5 days", "8 days"],
        "answer": "5 days"
    },
    {
        "question": "What is the next number in the series: 2, 6, 12, 20, 30, ?",
        "options": ["40", "42", "44", "46"],
        "answer": "42"
    },
    {
        "question": "A rectangle has a length of 12 cm and width of 8 cm. What is its area?",
        "options": ["80 cm²", "96 cm²", "100 cm²", "120 cm²"],
        "answer": "96 cm²"
    },
    {
        "question": "If the ratio of boys to girls in a class is 3:2 and there are 30 boys, how many girls are there?",
        "options": ["15", "18", "20", "25"],
        "answer": "20"
    },
    {
        "question": "What is 15% of 200?",
        "options": ["25", "30", "35", "40"],
        "answer": "30"
    },
    {
        "question": "A car travels 240 km in 4 hours. What is its speed in m/s?",
        "options": ["15 m/s", "16.67 m/s", "20 m/s", "25 m/s"],
        "answer": "16.67 m/s"
    },
    {
        "question": "If x + 5 = 12, what is the value of 2x?",
        "options": ["7", "10", "14", "24"],
        "answer": "14"
    },
    {
        "question": "Which number is a prime number?",
        "options": ["15", "21", "29", "33"],
        "answer": "29"
    }
]

# Clear existing questions
mongo.db.questions.delete_many({})

# Insert new questions
mongo.db.questions.insert_many(questions)

print(f"Successfully inserted {len(questions)} questions into MongoDB Atlas!")
