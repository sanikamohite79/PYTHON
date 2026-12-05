from fastapi import APIRouter
from typing import List

from app.controllers.result_controller import ResultController

from app.schemas.result_schema import (
    ResultCreate,
    ResultUpdate,
    ResultResponse
)


router = APIRouter(
    prefix="/api/results",
    tags=["Results"]
)

controller = ResultController()


@router.post("/", response_model=ResultResponse)
def create_result(result_data: ResultCreate):

    return controller.create_result(result_data)


@router.get("/", response_model=List[ResultResponse])
def get_all_results():

    return controller.get_all_results()


@router.get("/{result_id}", response_model=ResultResponse)
def get_result_by_id(result_id: int):

    return controller.get_result_by_id(result_id)


@router.get("/student/{student_id}", response_model=List[ResultResponse])
def get_result_by_student_id(student_id: int):

    return controller.get_result_by_student_id(student_id)



