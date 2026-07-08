from schema import UpdateShipments
from sqlalchemy.orm import Session
from models import ShipmentModel





def update_shipment_service(id: int, up_shipment: UpdateShipments, db: Session):
    db_shipment = db.query(ShipmentModel).filter(ShipmentModel.id == id).first()
    if not db_shipment:
        return None
    for key, value in up_shipment.model_dump().items():
        setattr(db_shipment, key, value)
        
    db.commit()
    db.refresh(db_shipment)
    return db_shipment