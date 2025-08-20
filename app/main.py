from fastapi import FastAPI # type: ignore

from configuration.db import engine, Base
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from configuration.env import Config
from api.admin.router import *

from api.ecommerce.router import *
from api.cart.router import *
from utils.default import create_default_user

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(admin_router)

app.include_router(product_router)
app.include_router(user_cart_router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

create_default_user()


if __name__ == "__main__":
    uvicorn.run(app, host=Config.get("host"), port=int(Config.get("port", 7005)))
