from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)


router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)


@router.post("/")
async def upload_file(
    file: UploadFile = File(...)
):

    allowed = [
        ".csv",
        ".xlsx"
    ]


    filename = (
        file.filename
        or ""
    ).lower()


    if not any(
        filename.endswith(ext)
        for ext in allowed
    ):

        raise HTTPException(
            status_code=400,
            detail=(
                "Only CSV and XLSX "
                "files are supported."
            )
        )


    content = await file.read()


    return {

        "filename":
            file.filename,

        "size":
            len(content),

        "message":
            "File received successfully."

    }