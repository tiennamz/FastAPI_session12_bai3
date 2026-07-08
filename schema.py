from pydantic import BaseModel


class UpdateShipments(BaseModel):
    receiver_name: str
    delivery_address: str