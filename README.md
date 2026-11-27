# Design pattern examples

Run the standalone demonstrations with:

```sh
python3 without_singleton.py
python3 singleton_demo.py
python3 factory_demo.py
```

For the factory example, enter `sqlite`, `mysql`, or `mongodb` when prompted.
The repositories return dummy data; no database setup is required. This is a
Simple Factory, not the formal GoF Factory Method pattern.

To run both FastAPI examples:

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
uvicorn main:app --reload
```

Visit http://127.0.0.1:8000/docs to try `/employees`, `/departments`, and
`/employees/{db_type}`. The first two share one singleton in each process;
unsupported database types return HTTP 400.

The singleton uses dummy database logic and is not thread-safe. Production
systems should use appropriate synchronization or FastAPI lifespan management
with a database connection pool. Each Uvicorn worker process has its own
instance, and the displayed object IDs vary between runs.