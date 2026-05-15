from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.exceptions import EntityNotFoundError
from app.models import Client
from app.schemas import ClientCreate, ClientUpdate
from app.services.client_health import refresh_client_health_score


def list_clients(db: Session, *, skip: int = 0, limit: int = 20) -> list[Client]:
    statement = select(Client).offset(skip).limit(limit).order_by(Client.id)
    return list(db.scalars(statement).all())


def get_client_by_id(db: Session, client_id: int) -> Client:
    client = db.get(Client, client_id)
    if client is None:
        raise EntityNotFoundError("Client", client_id)
    return client


def create_client(db: Session, payload: ClientCreate) -> Client:
    try:
        client = Client(**payload.model_dump())
        db.add(client)
        db.flush()
        refresh_client_health_score(db, client)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise

    db.refresh(client)
    return client


def update_client(db: Session, client_id: int, payload: ClientUpdate) -> Client:
    client = get_client_by_id(db, client_id)
    for field_name, value in payload.model_dump(exclude_unset=True).items():
        setattr(client, field_name, value)

    refresh_client_health_score(db, client)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise

    db.refresh(client)
    return client


def delete_client(db: Session, client_id: int) -> None:
    client = get_client_by_id(db, client_id)
    db.delete(client)
    db.commit()
