from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.services import math_service
from app.models.request_model import RequestLog
from app.database import SessionLocal


router = APIRouter(prefix="/api", tags=["math"])

async def get_db():
    async with SessionLocal() as session:
        yield session

@router.get("/power")
async def power(base: int, exp: int, db: AsyncSession = Depends(get_db)):
    result = math_service.calculate_pow(base, exp)
    await save_log(db, "pow", f"{base}^{exp}", str(result))
    return {"result": result}

@router.get("/fib")
async def fib(n: int, db: AsyncSession = Depends(get_db)):
    result = math_service.calculate_fib(n)
    await save_log(db, "fib", str(n), str(result))
    return {"result": result}

@router.get("/factorial")
async def factorial(n: int, db: AsyncSession = Depends(get_db)):
    result = math_service.calculate_factorial(n)
    await save_log(db, "factorial", str(n), str(result))
    return {"result": result}

async def save_log(db: AsyncSession, operation: str, input_value: str, result: str):
    log = RequestLog(operation=operation, input_value=input_value, result=result)
    db.add(log)
    await db.commit()

