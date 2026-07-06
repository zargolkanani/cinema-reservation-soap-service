import sqlite3
from flask import Flask
from werkzeug.middleware.dispatcher import DispatcherMiddleware

from spyne import (
    Application,
    rpc,
    ServiceBase,
    Integer,
    Unicode,
    Iterable,
    ComplexModel,
    Fault
)

from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication

app = Flask(__name__)

# =========================================================
# Models
# =========================================================

class MovieModel(ComplexModel):
    movie_id = Integer
    title = Unicode
    genre = Unicode
    duration = Integer


class ShowTimeModel(ComplexModel):
    showtime_id = Integer
    movie_id = Integer
    time = Unicode


class ReservationModel(ComplexModel):
    reservation_id = Integer
    seat = Unicode
    customer_name = Unicode
    showtime_id = Integer


class ReservationResponse(ComplexModel):
    reservation_id = Integer
    status = Unicode


# =========================================================
# Service
# =========================================================

class CinemaService(ServiceBase):

    # -----------------------------------------------------
    # Get Movies
    # -----------------------------------------------------
    @rpc(_returns=Iterable(MovieModel))
    def GetMovies(ctx):

        conn = sqlite3.connect('cinema.db')
        cursor = conn.cursor()

        cursor.execute("""
            SELECT movie_id, title, genre, duration
            FROM Movies
        """)

        rows = cursor.fetchall()
        conn.close()

        for row in rows:
            yield MovieModel(
                movie_id=row[0],
                title=row[1],
                genre=row[2],
                duration=row[3]
            )

    # -----------------------------------------------------
    # Get ShowTimes (FIXED INDENTATION)
    # -----------------------------------------------------
    @rpc(Integer, _returns=Iterable(ShowTimeModel))
    def GetShowTimes(ctx, movie_id):

        conn = sqlite3.connect('cinema.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT movie_id FROM Movies WHERE movie_id = ?",
            (movie_id,)
        )

        movie = cursor.fetchone()

        if not movie:
            conn.close()
            raise Fault(
                faultcode='Client.MovieNotFound',
                faultstring=f'Movie {movie_id} not found.'
            )

        cursor.execute("""
            SELECT showtime_id, movie_id, time
            FROM ShowTimes
            WHERE movie_id = ?
        """, (movie_id,))

        rows = cursor.fetchall()
        conn.close()

        result = []

        for row in rows:
            result.append(
                ShowTimeModel(
                    showtime_id=row[0],
                    movie_id=row[1],
                    time=row[2]
                )
            )

        return result

    # -----------------------------------------------------
    # Reserve Seat
    # -----------------------------------------------------
    @rpc(Integer, Integer, Unicode, Unicode,
         _returns=ReservationResponse)
    def ReserveSeat(ctx, movie_id, showtime_id,
                    seat_number, customer_name):

        conn = sqlite3.connect('cinema.db')
        cursor = conn.cursor()

        cursor.execute("""
            SELECT showtime_id
            FROM ShowTimes
            WHERE showtime_id = ?
            AND movie_id = ?
        """, (showtime_id, movie_id))

        if not cursor.fetchone():
            conn.close()
            raise Fault('Client.InvalidShowTime', 'Invalid showtime')

        cursor.execute("""
            SELECT reservation_id
            FROM Reservations
            WHERE showtime_id = ?
            AND seat = ?
        """, (showtime_id, seat_number))

        if cursor.fetchone():
            conn.close()
            raise Fault('Client.DuplicateBooking', 'Seat already reserved')

        cursor.execute("""
            INSERT INTO Reservations (showtime_id, seat, customer_name)
            VALUES (?, ?, ?)
        """, (showtime_id, seat_number, customer_name))

        res_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return ReservationResponse(
            reservation_id=res_id,
            status='Success'
        )

    # -----------------------------------------------------
    # Cancel Reservation
    # -----------------------------------------------------
    @rpc(Integer, _returns=Unicode)
    def CancelReservation(ctx, reservation_id):

        conn = sqlite3.connect('cinema.db')
        cursor = conn.cursor()

        cursor.execute("""
            SELECT reservation_id
            FROM Reservations
            WHERE reservation_id = ?
        """, (reservation_id,))

        if not cursor.fetchone():
            conn.close()
            raise Fault('Client.ReservationNotFound', 'Not found')

        cursor.execute("""
            DELETE FROM Reservations
            WHERE reservation_id = ?
        """, (reservation_id,))

        conn.commit()
        conn.close()

        return f"Reservation {reservation_id} canceled"

    # -----------------------------------------------------
    # Get Reservation
    # -----------------------------------------------------
    @rpc(Integer, _returns=ReservationModel)
    def GetReservation(ctx, reservation_id):

        conn = sqlite3.connect('cinema.db')
        cursor = conn.cursor()

        cursor.execute("""
            SELECT reservation_id, seat, customer_name, showtime_id
            FROM Reservations
            WHERE reservation_id = ?
        """, (reservation_id,))

        row = cursor.fetchone()
        conn.close()

        if not row:
            raise Fault('Client.ReservationNotFound', 'Not found')

        return ReservationModel(
            reservation_id=row[0],
            seat=row[1],
            customer_name=row[2],
            showtime_id=row[3]
        )


# =========================================================
# SOAP App
# =========================================================

soap_app = Application(
    [CinemaService],
    tns='spyne.cinema.service',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

wsgi_soap_app = WsgiApplication(soap_app)

app.wsgi_app = DispatcherMiddleware(app.wsgi_app, {
    '/soap': wsgi_soap_app
})

# =========================================================
# Run
# =========================================================

if __name__ == '__main__':
    print("SOAP Server running:")
    print("http://localhost:8000/soap?wsdl")

    app.run(host='0.0.0.0', port=8000, debug=False)