User Configuration Manager

A Python-based application for managing user settings using dictionary operations. It allows users to add, update, delete, and view configuration settings.

📌 About the Project

The User Configuration Manager is a beginner-friendly Python project that demonstrates how dictionaries and functions can be used to manage structured data.

The application stores settings as key-value pairs and provides functions to perform basic configuration management operations.

✨ Features

- Add Settings: Add new settings with their corresponding values.
- Update Settings: Modify the values of existing settings.
- Delete Settings: Remove settings that are no longer needed.
- View Settings: Display all currently stored settings.
- Duplicate Prevention: Prevent adding a setting that already exists.
- Validation: Check whether a setting exists before updating or deleting it.
- Case Normalization: Convert setting names and values to lowercase when adding or updating.

🛠️ Technologies Used

- Python 3
- Dictionaries
- Functions
- Conditional Statements
- Loops
- String Formatting

📂 Project Structure

user-configuration-manager/
│
├── main.py
├── README.md
└── .gitignore

🚀 Getting Started

Prerequisites

- Python 3 installed on your device.
- A Python code editor or IDE.

Running the Project

1. Clone the repository:

git clone YOUR_REPOSITORY_URL

2. Navigate to the project folder:

cd user-configuration-manager

3. Run the program:

python main.py

💻 How It Works

The application stores configuration settings in a Python dictionary.

Example:

settings = {
    "anushka": "oct",
    "rai": "july",
    "sudipa": "march"
}

The available functions allow users to:

add_setting(settings, ("priya", "may"))
update_setting(settings, ("rai", "august"))
delete_setting(settings, "sudipa")
view_settings(settings)

Each function returns a message describing the result of the operation.

🎯 Learning Objectives

This project demonstrates practical use of:

- Python dictionaries and key-value pairs.
- Defining and calling functions.
- Dictionary insertion, modification and deletion.
- Conditional logic.
- Iterating through dictionaries.
- Handling missing and duplicate keys.
- Returning formatted strings from functions.

🔮 Future Improvements

Possible future enhancements:

- Interactive command-line menu.
- User input instead of predefined test data.
- Permanent storage using JSON files.
- Configuration search functionality.
- Better input validation.
- Automated unit testing.

👨‍💻 Author

Created as a personal Python programming project to develop programming skills and explore data management.

📜 License

No license specified.
