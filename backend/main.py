from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine

from routes.upload import router as upload_router
from routes.analysis import router as analysis_router
from routes.accounts import router as accounts_router
from routes.network import router as networks_router


# Create database tables

Base.metadata.create_all(
    bind=engine
)


app = FastAPI(

    title="FlowTrace",

    description=(
        "AI-Powered Financial Fraud "
        "Network & Money-Mule "
        "Detection System"
    ),

    version="1.0.0"

)


# Frontend connection

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)


# Register routes

app.include_router(
    upload_router
)

app.include_router(
    analysis_router
)

app.include_router(
    accounts_router
)

app.include_router(
    networks_router
)


@app.get("/")
def root():

    return {

        "application":
            "FlowTrace",

        "status":
            "running",

        "version":
            "1.0.0"

    }