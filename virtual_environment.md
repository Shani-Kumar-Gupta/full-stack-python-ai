# What is Virtual Environment?

Why does it even exist and why do we even have the virtual environment?
It's like safeguarding your application from other versions and don't clutter your operating system and also so that your program actually moves safely in other environment as well on Linux, on Mac or other people's computer.

How to create a Virtual Environment to isolate the piece of code instead install it in your whole OS?
Step 1: Command - python3 -m venv .venv
Step 2: Activate Virtual Environment - source .venv/bin/activate

Now why virtual environment? - Third-party module
Option 1:

pip install flask
pip install requests

Option 2:
create requirements.txt under root folder
inside requirements.txt > requests
                          flask

Then run below command in terminal to install all the modules or third-party libraries:
pip install -r requirements.txt

Deactivate Virtual Environment:
deactivate

Traditional Way - Venv
New Way - uv
