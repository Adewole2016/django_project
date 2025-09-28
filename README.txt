Water Control Project (NodeMCU + Django)
=======================================

Contents:
- nodemcusketch/nodemcusketch.ino   : NodeMCU Arduino sketch (ESP8266)
- django_project/                   : Django web project (watercontrol)
  - manage.py
  - watercontrol/                   : project settings
  - monitor/                        : Django app
    - migrations/
    - templates/monitor/dashboard.html
    - static/monitor/js/dashboard.js
- requirements.txt
- README (this file)

Quick start (Django):
1. Create python venv and install requirements:
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

2. From django_project directory run:
   python manage.py migrate
   python manage.py runserver 0.0.0.0:8000

3. Update the NodeMCU sketch WiFi credentials and DJANGO_SERVER (IP and port).
   The NodeMCU sends POSTs to /water/update/ and polls GET /water/command/ for remote commands.

NodeMCU behavior:
- Reads three probes (LOW, MIDDLE, HIGH), controls relay in auto/manual mode.
- Displays status on 16x2 I2C LCD.
- POSTs status to Django every 2s, and GETs remote commands.

Notes:
- The project is intentionally simple and meant for local network use.
- Secure and production deployment steps are not included.
