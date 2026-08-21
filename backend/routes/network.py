from fastapi import APIRouter


router = APIRouter(
    prefix="/networks",
    tags=["Networks"]
)


@router.get("/")
def get_networks():

    return {

        "message":
            "Network results are returned "
            "from the analysis endpoint.",

        "endpoint":
            "/analysis/"

    }