# Bakery Production

A bakery production management system to manage supplies, recipes, production costs, and profitability with Python and SQLite.

## Description

Bakery Production is a system designed to organize bakery production workflows.

The application allows users to manage supplies, create recipes, calculate production costs, estimate profits, and keep a production history.

## Features

- Supply management
- Recipe creation and management
- Recipe cost calculation
- Profit calculation
- Production records
- Production history
- SQLite database persistence

## Technologies

- Python
- SQLite
- Object-Oriented Programming
- Repository Pattern
- Service Layer Architecture

## Project Structure

```
src/
│
├── controllers/     # Application flow and user interaction
├── models/          # Data models
├── repositories/    # Database operations
├── services/        # Business logic
├── database/        # SQLite connection and tables
├── ui/              # Console interface
├── utils/           # Utility functions and helpers
└── main.py
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project folder:

```bash
cd Bakery_Production
```

Run the application:

```bash
python src/main.py
```

## Current Version

The current version provides a functional console-based system with SQLite persistence.

Future improvements will include a graphical user interface and additional production management features.

## License

This project is for learning and development purposes.