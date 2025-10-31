import requests

class EmployeeRepository:
    def __init__(self):
        self.api_url = "https://example.com/api/employees"

    def get_employees(self):
        response = requests.get(self.api_url)
        if response.status_code == 200:
            employees = response.json()
            return sorted(employees, key=lambda x: x['id'])
        else:
            return []
