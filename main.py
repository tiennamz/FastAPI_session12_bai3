from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from shipment_services import update_shipment_service
from schema import UpdateShipments


app = FastAPI()


@app.put('/shipment/{shipment_id}')
def update_shipment(shipment_id: int, shipment_update: UpdateShipments, db: Session = Depends(get_db)):
    upd_shipment = update_shipment_service(shipment_id, shipment_update, db)
    if not upd_shipment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='ID not found'
        )
        
    return {
        'message':'Success',
        'data': upd_shipment
            
    }