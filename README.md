# Bakery Production

A desktop application for bakery production management, built with **Python**, **PySide6**, and **SQLite**.

## Description

Bakery Production is designed to simplify bakery production planning and cost analysis.

The application allows users to manage supplies, create recipes, calculate production costs, estimate selling prices and profitability, register production batches, and maintain a complete production history.

Unlike a traditional inventory system, this project focuses on **production management and cost calculation** rather than stock control.

## Features

* Desktop graphical interface with PySide6
* Supply management
* Recipe creation and management
* Recipe cost calculation
* Selling price and profit estimation
* Production registration
* Production history
* SQLite database persistence
* Modular architecture for future expansion

## Technologies

* Python
* PySide6
* SQLite
* Object-Oriented Programming
* Repository Pattern
* Service Layer Architecture

## Project Structure

```text
src/
│
├── controllers/     # Application controllers
├── database/        # SQLite database connection and setup
├── models/          # Data models
├── repositories/    # Data access layer
├── services/        # Business logic
├── ui/              # PySide6 graphical interface
├── utils/           # Utility functions
└── main.py
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd Bakery_Production
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python src/main.py
```

## Current Version

The application currently provides:

* Complete desktop interface
* SQLite database integration
* Supply management
* Recipe management
* Production registration
* Production history
* Cost and profitability calculations

The project continues to evolve with new production management features and usability improvements.

## Roadmap

Planned improvements include:

* Product catalog management
* Improved reporting and statistics
* Advanced production planning
* Data export
* Enhanced user experience
* Additional business management tools

## License

This project was created for learning purposes and as a foundation for a real-world bakery production management system.
