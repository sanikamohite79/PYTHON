from app.repositories.result_repository import ResultRepository


class ResultService:

    def __init__(self):
        self.repository = ResultRepository()

    def create_result(self, result_data):
        return self.repository.create_result(result_data)

    def get_result_by_id(self, result_id):
        return self.repository.get_result_by_id(result_id)

    def get_result_by_student_id(self, student_id):
        return self.repository.get_result_by_student_id(student_id)

    def get_all_results(self):
        return self.repository.get_all_results()

