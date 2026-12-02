from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)

from config import Config
from database import (
    db, ParkingSlot, Vehicle, Booking, Activity
)

from modules.parking import initialize_slots, get_all_slots
from modules.vehicle import vehicle_entry, vehicle_exit
from modules.booking import create_booking, cancel_booking
from modules.analytics import get_dashboard_data
from modules.hardware import get_hardware_status

app = Flask(__name__, template_folder="TEMPLATES")
app.config.from_object(Config)

db.init_app(app)


with app.app_context():
    db.create_all()
    initialize_slots()


@app.route("/")
def dashboard():
    slots = get_all_slots()
    stats = get_dashboard_data()

    activities = Activity.query.order_by(
        Activity.created_at.desc()
    ).limit(8).all()

    hardware = get_hardware_status()

    return render_template(
        "dashboard.html",
        slots=slots,
        stats=stats,
        activities=activities,
        hardware=hardware
    )


@app.route("/parking")
def parking():
    slots = get_all_slots()

    return render_template(
        "parking.html",
        slots=slots
    )


@app.route("/vehicle/entry", methods=["POST"])
def entry():
    plate = request.form.get("plate_number", "")

    success, message = vehicle_entry(plate)

    flash(message, "success" if success else "error")

    return redirect(url_for("dashboard"))


@app.route("/vehicle/exit/<int:slot_id>", methods=["POST"])
def exit_vehicle(slot_id):
    success, message = vehicle_exit(slot_id)

    flash(message, "success" if success else "error")

    return redirect(url_for("dashboard"))


@app.route("/bookings")
def bookings():
    booking_list = Booking.query.order_by(
        Booking.created_at.desc()
    ).all()

    slots = ParkingSlot.query.filter_by(
        status="available"
    ).all()

    return render_template(
        "bookings.html",
        bookings=booking_list,
        slots=slots
    )


@app.route("/booking/create", methods=["POST"])
def booking_create():
    plate = request.form.get("plate_number", "")

    slot_id = request.form.get("slot_id")

    if not slot_id:
        flash("Please select a parking slot.", "error")
        return redirect(url_for("bookings"))

    success, message = create_booking(plate, int(slot_id))

    flash(message, "success" if success else "error")

    return redirect(url_for("bookings"))


@app.route("/booking/cancel/<int:booking_id>", methods=["POST"])
def booking_cancel(booking_id):
    success, message = cancel_booking(booking_id)

    flash(message, "success" if success else "error")

    return redirect(url_for("bookings"))


@app.route("/history")
def history():
    activities = Activity.query.order_by(
        Activity.created_at.desc()
    ).all()

    vehicles = Vehicle.query.order_by(
        Vehicle.entry_time.desc()
    ).limit(30).all()

    return render_template(
        "history.html",
        activities=activities,
        vehicles=vehicles
    )


@app.route("/admin")
def admin():
    stats = get_dashboard_data()
    slots = get_all_slots()

    return render_template(
        "admin.html",
        stats=stats,
        slots=slots
    )


@app.route("/admin/reset", methods=["POST"])
def reset_demo():
    Vehicle.query.delete()
    Booking.query.delete()
    Activity.query.delete()

    for slot in ParkingSlot.query.all():
        slot.status = "available"

    db.session.commit()

    flash("Demo data reset successfully.", "success")

    return redirect(url_for("admin"))


if __name__ == "__main__":
    app.run(debug=True)
