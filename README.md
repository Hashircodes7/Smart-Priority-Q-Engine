# Smart Priority-Q Engine (Django REST Framework)

## Overview
This project is a **Smart Priority-Q Backend** built using **Django REST Framework (DRF)**.  
It was developed with a focus on understanding backend concepts deeply rather than just building CRUD APIs.

The system manages a **priority-based queue**, where patients are ordered dynamically based on calculated priority scores instead of simple FIFO ordering.


## Key Learning Objectives
This project was created to explore and practice:

- Django REST Framework architecture
- Separation of concerns (views vs business logic)
- Priority-based queue algorithms
- Database transactions and data consistency
- Queue state transitions (Waiting → Serving → Served)
- Backend thinking beyond basic CRUD operations


## Core Features

### Patient Management
- Add new patients with age and type (Normal, Emergency, Appointment, Senior)
- Automatically calculate priority score upon entry

### Smart Queue Logic
- Priority score based on:
  - Age group
  - Patient type
  - Base priority
- Dynamic queue positioning
- Automatic shifting of queue positions
- Atomic operations using database transactions

### Queue State Handling
- Waiting
- Serving
- Served
- Left / Cancelled / Timeout

### Served Patients & Billing
- Track served patients separately
- Generate billing records with payment status

---

## Technical Highlights
- Business logic extracted into a dedicated `logic.py` module
- Transaction-safe queue updates using `@transaction.atomic`
- Clean DRF APIViews with minimal logic
- Structured serializers for nested data representation

---

## Technologies Used
- Python
- Django
- Django REST Framework
- PostgreSQL (DataBase)

---

## Disclaimer
This project is **learning-focused** .The primary goal was to understand **DRF internals,backend logic, queue handling** in a deep and practical way.



## Author
Hashir  
BSCS Student | Backend Engineer
