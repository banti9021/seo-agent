from sqlalchemy import select
from sqlalchemy.orm import Session
from database.models import Client
from schemas import ClientCreate, ClientUpdate

def list_clients(db: Session) -> list[Client]:
    return list(db.scalars(select(Client).order_by(Client.id.desc())).all())

def get_client(db: Session, client_id: int) -> Client | None:
    return db.get(Client, client_id)

def create_client(db: Session, payload: ClientCreate) -> Client:
    client = Client(**payload.model_dump(mode="json"))
    db.add(client)
    db.commit()
    db.refresh(client)
    return client

def update_client(db: Session, client: Client, payload: ClientUpdate) -> Client:
    for key, value in payload.model_dump(exclude_unset=True, mode="json").items():
        setattr(client, key, value)
    db.commit()
    db.refresh(client)
    return client

def delete_client(db: Session, client: Client) -> None:
    db.delete(client)
    db.commit()
