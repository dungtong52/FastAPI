from fastapi import APIRouter
from schemas.service import WebService

router = APIRouter()

@router.get("/services", response_model=list[WebService])
def get_services():
    return [
        {
            "id": 1,
            "name": "REST API",
            "description": "Dịch vụ web sử dụng HTTP và JSON"
        },
        {
            "id": 2,
            "name": "SOAP",
            "description": "Dịch vụ web dựa trên XML"
        },
        {
            "id": 3,
            "name": "GraphQL",
            "description": "Dịch vụ web truy vấn dữ liệu linh hoạt"
        },
    ]