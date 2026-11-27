from fastapi import FastAPI, HTTPException

from factory_demo import EmployeeService, RepositoryFactory


app = FastAPI()


class DatabaseConnection:
	_instance = None

	def __new__(cls):
		if cls._instance is None:
			cls._instance = super().__new__(cls)
			print("Database manager created")
		return cls._instance

	def get_connection(self):
		return "Database connection successful"


@app.get("/employees")
def get_employees():
	db = DatabaseConnection()
	return {
		"service": "Employee Service",
		"connection": db.get_connection(),
		"object_id": id(db),
	}


@app.get("/departments")
def get_departments():
	db = DatabaseConnection()
	return {
		"service": "Department Service",
		"connection": db.get_connection(),
		"object_id": id(db),
	}


@app.get("/employees/{db_type}")
def get_employees_by_database(db_type: str):
	try:
		repository = RepositoryFactory.create_repository(db_type)
	except ValueError as error:
		raise HTTPException(status_code=400, detail=str(error)) from error

	service = EmployeeService(repository)
	return {"database": db_type, "employees": service.get_employees()}
print(service.get_employees())