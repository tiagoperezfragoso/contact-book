📒 Contact Book (Python Project)

A simple Contact Book application written in Python that allows you to store, search, list, add, and delete contacts.
The data is stored in a JSON file so that contacts are persistent even after restarting the program.

This project demonstrates skills in:

Python basics (functions, loops, conditionals, lists, and dictionaries)

File handling (reading/writing JSON files)

Data persistence

User interaction with CLI menus

🚀 Features

➕ Add a new contact (name, email, phone)

📋 List all contacts

🔎 Search for a contact by name

❌ Delete a contact

💾 Persistent storage (all data saved in a contacts.json file)

📂 Project Structure
contacts/
│
├── src/
│   └── main.py        # Main application
│   └── contacts.json # JSON file where contacts are stored
└── README.md

⚡ Example of contacts.json
[
    {
        "name": "Tiago Fragoso",
        "email": "tiago@mail.com",
        "phone": "555145874512"
    },
    {
        "name": "Jessica Fragoso",
        "email": "jessica@mail.com",
        "phone": "552147854"
    }
]

🛠️ How to Run

Clone this repository:

git clone https://github.com/tiagoperezfragoso/contact-book.git


Navigate to the project folder:

cd contact-book/src


Run the program:

python main.py

🎯 Future Improvements

Add update/edit contact feature

Improve search with case-insensitive matching

Create a simple GUI with Tkinter or a Web version using Flask

📚 Learning Goals

This project is part of a Python learning journey to go beyond basics and demonstrate intermediate skills.
It’s designed to show recruiters:

Problem-solving ability

Clean and structured code

Understanding of data persistence