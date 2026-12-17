# Car-parking-system
Application for easier management of a car park system


The car parking management system is a python application that is designed to help staff manage vehicles entering and exiting their car park

The system created records of vehicle registration numbers, their entry/exit time and the parking charge

## How to run

Install python and projects dependancies

Run:

  pip install -r requirements

  Start the application
   
    Streamlit run app/py

    Open the local web address provided by streamlit

    ##Projects purpose

    This application is meant to demonstrate software development

User instruction:
Enter a vehicles registration to record its entry when the vehicle leaves the car park you enter its registration to calculate the parking fee and update its record you can use the dashboard to view the available spaces and look at previous records on the parking history

Structure of code:

app.py – User interface

database.py – Database management

parking.py – Parking logic and fee calculations

requirements.txt – Required libraries

test_parking.py – Automated tests

Code quality:
ruff check .
ruff format --check .

Tests/code review:
Automated tests check parking fee calculations 

Deployment:
The application can be deployed with Streamlit community cloud by connecting the GitHub repository and by selecting the app.py file as the main application file
