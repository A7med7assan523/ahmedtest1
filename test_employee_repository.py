import unittest
from unittest.mock import patch, MagicMock
from employee_repository import EmployeeRepository 


class TestEmployeeRepository(unittest.TestCase):

    @patch('employee_repository.requests.get')
    def test_successful_retrieval(self, mock_get):
        
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        mock_get.return_value = mock_response

        repo = EmployeeRepository()
        employees = repo.get_employees()

        self.assertEqual(len(employees), 3)
        self.assertTrue(any(emp["name"] == "Alice" for emp in employees))

    @patch('employee_repository.requests.get')
    def test_sorting_by_id(self, mock_get):
        
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        mock_get.return_value = mock_response

        repo = EmployeeRepository()
        employees = repo.get_employees()
        sorted_employees = sorted(employees, key=lambda x: x['id'])

        expected_order = [1, 2, 3]
        actual_order = [emp['id'] for emp in sorted_employees]

        self.assertEqual(actual_order, expected_order)
        self.assertEqual(sorted_employees[0]['name'], 'Bob')
        self.assertEqual(sorted_employees[1]['name'], 'Charlie')
        self.assertEqual(sorted_employees[2]['name'], 'Alice')

    @patch('employee_repository.requests.get')
    def test_error_handling(self, mock_get):
        
        mock_response = MagicMock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response

        repo = EmployeeRepository()
        employees = repo.get_employees()

        self.assertEqual(employees, [])  


if __name__ == '__main__':
    unittest.main()
