from datetime import datetime
from database import db, ParkingSlot, Activity


def initialize_slots():
    for number in range(1, 9):
        slot_name = f"P{number}"

        existing = ParkingSlot.query.filter_by(
            slot_number=slot_name
        ).first()

        if not existing:
            db.session.add(
                ParkingSlot(slot_number=slot_name)
            )

    db.session.commit()


def get_available_slot():
    return ParkingSlot.query.filter_by(
        status="available"
    ).order_by(ParkingSlot.id).first()


def get_all_slots():
    return ParkingSlot.query.order_by(
        ParkingSlot.id
    ).all()


def update_slot_status(slot, status):
    slot.status = status
    slot.updated_at = datetime.utcnow()

    db.session.add(
        Activity(message=f"{slot.slot_number} status changed to {status}")
    )

    db.session.commit()