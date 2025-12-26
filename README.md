How to Run the System: 
PS. Make sure the virtual environment is activated before running the system.

Step 1: Get the Project Files
Copy the source code or clone the project repository from GitHub: https://github.com/zense17/inventorymanagement.git
git clone https://github.com/zense17/inventorymanagement.git
cd inventorymanagement

Step 2: Create a Virtual Environment 
Create and activate a Python virtual environment to isolate dependencies.
python -m venv venv
Activate the virtual environment:
venv\Scripts\activate

Step 3: Install Required Dependencies
Install all required Python packages:
pip install -r requirements.txt

Step 4: Initialize the Database
Run the database initialization script:
python create_db.py

Step 5: Run the Application
Start the Flask application:
python app.py

Step 6: Access the System
Open a web browser and go to:
http://127.0.0.1:5000



