from fastapi import Request, HTTPException
from fastapi.exceptions import RequestValidationError
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from fastapi import FastAPI

class ExceptionMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
            return response
        except RequestValidationError as e:
            return JSONResponse(
                status_code=400,
                content={"detail": "Validation error", "errors": e.errors()},
            )
        except HTTPException as e:
            return JSONResponse(
                status_code=e.status_code,
                content={"detail": e.detail},
            )
        except Exception as e:
            return JSONResponse(
                status_code=500,
                content={"detail": "Internal server error", "errors": str(e)},
            )

app = FastAPI()
app.add_middleware(ExceptionMiddleware)