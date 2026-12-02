from database import ParkingSlot, Vehicle, Booking


def get_dashboard_data():

    total = ParkingSlot.query.count()

    available = ParkingSlot.query.filter_by(
        status="available"
    ).count()

    occupied = ParkingSlot.query.filter_by(
        status="occupied"
    ).count()

    reserved = ParkingSlot.query.filter_by(
        status="reserved"
    ).count()

    percentage = (
        round((occupied / total) * 100, 1)
        if total else 0
    )

    active_vehicles = Vehicle.query.filter_by(
        status="inside"
    ).count()

    active_bookings = Booking.query.filter_by(
        status="active"
    ).count()

    return {
        "total": total,
        "available": available,
        "occupied": occupied,
        "reserved": reserved,
        "percentage": percentage,
        "active_vehicles": active_vehicles,
        "active_bookings": active_bookings
    }