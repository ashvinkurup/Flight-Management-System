# Flight Management System (FMS)

A Python-based command-line Flight Management System built as part of a project. 
The system provides both **Admin** and **User** functionalities, supports flight and seat management, and uses a MySQL backend along with `.dat` files for storing seat availability.

---

## Features

### **User Functions**
- Create an account and log in
- View all available flights
- Book seats for any flight
- Cancel existing bookings
- View personal booking history

### **Admin Functions**
- Add new flights  
- Update or delete flights  
- Modify flight status (Delayed / On-time / Cancelled)  
- View flight details and seat availability  

---

## Tech Stack

- **Python 3**
- **MySQL** database (`mysql-connector-python`)
- **Pickle** for storing per-flight seat `.dat` files
- **Command-line interface** (CLI)

---
