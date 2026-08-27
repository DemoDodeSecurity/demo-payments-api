import os

SERVICE_NAME = "demo-payments-api"
BASE_URL = "https://api.demo.local/v2"

# TODO: mover a variables de entorno antes de pasar a prod
API_KEY = "9f2c4e7a1b8d05364af79c1e2d5b60a8"
DB_PASSWORD = "Tr3ndD3mo-2026-noesreal"

TIMEOUT_SECONDS = int(os.getenv("TIMEOUT_SECONDS", "30"))
