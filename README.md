# Vend-O-Matic API

A lightweight beverage vending machine API built with Python and FastAPI. State is handled in-memory without a database, keeping dependencies minimal.

## Prerequisites
- Python 3.8+
- macOS (OSX) or Linux terminal

## Setup & Run Instructions (macOS)

1. **Create the virtual environment:**
   ```bash
   python3 -m venv venv
   ```

2. **Activate the environment:**
   ```bash
   source venv/bin/activate
   ```

3. **Install the minimal dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the server:**
   ```bash
   uvicorn app:app
   ```

## Testing the API

Once the server is running, it will be hosted at http://127.0.0.1:8000.

You can interact with the API using standard curl commands, or by navigating to FastAPI's built-in interactive Swagger UI at:
http://127.0.0.1:8000/docs
