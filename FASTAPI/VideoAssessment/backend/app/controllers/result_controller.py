from fastapi import HTTPException

from app.services.result_service import ResultService


class ResultController:

    def __init__(self):
        self.service = ResultService()

    def create_result(self, result_data):
        return self.service.create_result(result_data)

    def get_result_by_id(self, result_id):

        result = self.service.get_result_by_id(result_id)

        if not result:
            raise HTTPException(
                status_code=404,
                detail="Result not found"
            )

        return result

    def get_result_by_student_id(self, student_id):

        results = self.service.get_result_by_student_id(student_id)

        if not results:
            raise HTTPException(
                status_code=404,
                detail="No results found for this student"
            )

        return results

    def get_all_results(self):
        return self.service.get_all_results()

    
    