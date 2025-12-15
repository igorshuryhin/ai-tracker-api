from typing import Annotated, Any, Dict, Optional
from fastapi.responses import JSONResponse
from typing_extensions import Doc
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel


class ExceptionDto[T](BaseModel):
    code: T
    detail: str


class APIException[T](HTTPException):
    code: T

    def __init__(
        self,
        code: T,
        status_code: Annotated[
            int,
            Doc("""
                    HTTP status code to send to the client.
                    """),
        ],
        detail: Annotated[
            Any,
            Doc("""
                    Any data to be sent to the client in the `detail` key of the JSON
                    response.
                    """),
        ] = None,
        headers: Annotated[
            Optional[Dict[str, str]],
            Doc("""
                    Any headers to send to the client in the response.
                    """),
        ] = None,
    ) -> None:
        super().__init__(status_code, detail, headers)
        self.code = code


def handle_api_exception(_: Request, exception: APIException):
    dto = ExceptionDto(
        code=exception.code,
        detail=exception.detail,
    )

    return JSONResponse(
        status_code=exception.status_code,
        content=dto.model_dump(mode="json"),
        headers=exception.headers,
    )


def add_api_exception_handler(app: FastAPI):
    app.add_exception_handler(APIException, handle_api_exception)  # type: ignore
