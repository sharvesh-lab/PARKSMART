from database import db, Booking, ParkingSlot, Activity
from datetime import datetime


def create_booking(plate_number, slot_id):
    plate_number = plate_number.strip().upper()

    if not plate_number:
        return False, "Enter vehicle number."

    slot = db.session.get(ParkingSlot, slot_id)

    if not slot or slot.status != "available":
        return False, "Selected slot is not available."

    slot.status = "reserved"
    slot.updated_at = datetime.utcnow()

    booking = Booking(
        plate_number=plate_number,
        slot_id=slot.id
    )

    db.session.add(booking)
    db.session.add(
        Activity(
            message=f"{plate_number} reserved {slot.slot_number}"
        )
    )

    db.session.commit()

    return True, f"Booking confirmed for {slot.slot_number}."


def cancel_booking(booking_id):
    booking = db.session.get(Booking, booking_id)

    if not booking or booking.status != "active":
        return False, "Active booking not found."

    slot = db.session.get(ParkingSlot, booking.slot_id)

    booking.status = "cancelled"

    if slot and slot.status == "reserved":
        slot.status = "available"
        slot.updated_at = datetime.utcnow()

    db.session.add(
        Activity(
            message=f"Booking cancelled for {booking.plate_number}"
        )
    )

    db.session.commit()

    return True, "Booking cancelled successfully."