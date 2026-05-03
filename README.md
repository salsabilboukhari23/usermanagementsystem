You are an expert Python developer.

Create a complete "User Management System" application using Python with the following requirements:

1. TECHNOLOGIES:

* Python 3
* Tkinter for the GUI (desktop application)
* MongoDB for database (using pymongo)

2. DATABASE:

* Database name: user_management
* Collection name: users
* Each user document must contain:

  * first_name (string)
  * last_name (string)
  * birth_date (string, format YYYY-MM-DD)
  * birth_place (string)
  * phone (string, must be unique)

3. FEATURES (CRUD):

* Add User:

  * Form input via GUI
  * Validate all fields (no empty values, correct date format)
  * Ensure phone number is unique
  * Save to MongoDB

* Display Users:

  * Show all users in a table (Tkinter Treeview)

* Search User:

  * Search dynamically by any field (name, phone, etc.)

* Update User:

  * Select user from table
  * Load data into form
  * Modify and update in MongoDB

* Delete User:

  * Select user
  * Confirmation dialog before deletion

4. ERROR HANDLING:

* Handle MongoDB connection errors
* Show user-friendly messages (success, error)

5. GUI REQUIREMENTS:

* Clean and simple interface
* Input form fields
* Buttons: Add, Update, Delete, Search
* Table to display users

6. CODE STRUCTURE:

* Separate files:

  * main.py
  * database.py
  * gui.py
  * models.py
* Use clean, readable, and well-commented code

7. EXTRA:

* Create MongoDB unique index for phone
* Use functions and modular design

Generate the full working code for all files.
