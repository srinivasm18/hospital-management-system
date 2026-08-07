from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions.custom_exceptions import (
    ResourceNotFoundException,
    BadRequestException,
    UnauthorizedException,
    ForbiddenException,
)

async def resource_not_found_handler(
    request: Request,
    exc: ResourceNotFoundException,
):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "message": exc.message,
            "status_code": 404,
        },
    )


async def bad_request_handler(
    request: Request,
    exc: BadRequestException,
):
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "message": exc.message,
            "status_code": 400,
        },
    )


async def unauthorized_handler(
    request: Request,
    exc: UnauthorizedException,
):
    return JSONResponse(
        status_code=401,
        content={
            "success": False,
            "message": exc.message,
            "status_code": 401,
        },
    )


async def forbidden_handler(
    request: Request,
    exc: ForbiddenException,
):
    return JSONResponse(
        status_code=403,
        content={
            "success": False,
            "message": exc.message,
            "status_code": 403,
        },
    )