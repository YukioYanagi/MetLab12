from fastapi import Depends, FastAPI, Query, Response, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.config import get_settings
from app.crud import create_client, delete_client, get_client_by_id, list_clients, update_client
from app.database import get_db
from app.exceptions import register_exception_handlers
from app.schemas import ClientCreate, ClientRead, ClientUpdate
from app.security import require_api_key

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="REST API for managing clients in a sales CRM.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "X-API-Key"],
)
register_exception_handlers(app)


@app.get("/", tags=["meta"])
def read_root() -> dict[str, str]:
    return {"message": "Sales CRM API is running."}


@app.get("/health", tags=["meta"])
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/clients", response_model=list[ClientRead], tags=["clients"])
def read_clients(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> list[ClientRead]:
    return list_clients(db, skip=skip, limit=limit)


@app.post(
    "/clients",
    response_model=ClientRead,
    status_code=status.HTTP_201_CREATED,
    tags=["clients"],
)
def create_client_endpoint(
    payload: ClientCreate,
    db: Session = Depends(get_db),
    _: None = Depends(require_api_key),
) -> ClientRead:
    return create_client(db, payload)


@app.get("/clients/{client_id}", response_model=ClientRead, tags=["clients"])
def read_client(client_id: int, db: Session = Depends(get_db)) -> ClientRead:
    return get_client_by_id(db, client_id)


@app.put("/clients/{client_id}", response_model=ClientRead, tags=["clients"])
def update_client_endpoint(
    client_id: int,
    payload: ClientUpdate,
    db: Session = Depends(get_db),
    _: None = Depends(require_api_key),
) -> ClientRead:
    return update_client(db, client_id, payload)


@app.delete("/clients/{client_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["clients"])
def delete_client_endpoint(
    client_id: int,
    db: Session = Depends(get_db),
    _: None = Depends(require_api_key),
) -> Response:
    delete_client(db, client_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

