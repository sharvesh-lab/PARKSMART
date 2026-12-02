from datetime import datetime
from database import db, Vehicle, Activity
from modules.parking import get_available_slot


def vehicle_entry(plate_number):
    plate_number = plate_number.strip().upper()

    if not plate_number:
        return False, "Enter a valid vehicle number."

    existing = Vehicle.query.filter_by(
        plate_number=plate_number,
        status="inside"
    ).first()

    if existing:
        return False, "This vehicle is already parked."

    slot = get_available_slot()

    if not slot:
        return False, "Sorry! No parking slots available."

    slot.status = "occupied"

    vehicle = Vehicle(
        plate_number=plate_number,
        slot_id=slot.id
    )

    db.session.add(vehicle)
    db.session.add(
        Activity(
            message=f"{plate_number} entered and occupied {slot.slot_number}"
        )
    )

    db.session.commit()

    return True, f"Vehicle assigned to {slot.slot_number}."


def vehicle_exit(slot_id):
    vehicle = Vehicle.query.filter_by(
        slot_id=slot_id,
        status="inside"
    ).first()

    if not vehicle:
        return False, "No active vehicle found in this slot."

    slot = vehicle.slot_id

    vehicle.status = "exited"
    vehicle.exit_time = datetime.utcnow()

    from database import ParkingSlot
    parking_slot = db.session.get(ParkingSlot, slot)

    if parking_slot:
        parking_slot.status = "available"
        parking_slot.updated_at = datetime.utcnow()

        db.session.add(
            Activity(
                message=f"{vehicle.plate_number} exited from {parking_slot.slot_number}"
            )
        )

    db.session.commit()

    return True, "Vehicle exit completed successfully."