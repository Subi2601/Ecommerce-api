#*********** Enviroment Settings ***********#
import os
from dotenv import load_dotenv # type: ignore


# load .env
load_dotenv()
print(os.getenv("PORT", 7005))
#*********** Enviroment Settings ***********#
common_settings = {
    "openapi_url":'/openapi.json',
    "docs_url": "/api/v1/docs",
    "redoc_url": "/api/v1/redoc",
    "title": "Varam App API.",
    "version": "0.0.1",
    "root_path": "/api"
}


environments = {
    "local": {
        **common_settings,
        "env": 'local',
        "port": f"{os.getenv('PORT',7005)}",
        "host": 'localhost',
        "database_URI": os.getenv('DATABASE_URL'),
        "log_level": "INFO",
        "swagger_path": f"http://localhost:{os.getenv('PORT', 7005)}/api/v1/docs",
        # "database_URI": f"postgresql://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_DB')}",
        "access_token_secret": os.getenv("ACCESS_TOKEN_SECRET"),
        "express_secret": os.getenv("EXPRESS_SECRET"),
        "algorithm": os.getenv("ALGORITHM"),

    },
}

#environments list
environments_list = [
                     environments["local"]
                     ]

# set environment
env = 0


# get environment
Config = environments_list[env]
print(os.environ.get("ALCHEMY_API_URL"))
