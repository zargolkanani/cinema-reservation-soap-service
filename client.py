from zeep import Client
from zeep.exceptions import Fault

WSDL_URL = "http://localhost:8000/soap?wsdl"

def run_tests():
    print("--- Connecting to SOAP Web Service ---")
    try:
        client = Client(WSDL_URL)
        print("Connected successfully!\n")
    except Exception as e:
        print(f"Connection Error: {e}")
        return

    # ========================================================
    #                     سناریوهای موفقیت‌آمیز
    # ========================================================
    print("========================================================")
    # test 1: Get Movies
    print("[TEST 1] Get Movies List:")
    movies = client.service.GetMovies()
    movie_list = []
    for m in movies:
        print(f"-> Movie: {m.title} | Genre: {m.genre} | ID: {m.movie_id}")
        movie_list.append(m)

    target_movie_id = movie_list[1].movie_id if len(movie_list) > 1 else 2

    # test 2: Get ShowTimes
    print(f"\n[TEST 2] Get ShowTimes for Movie ID {target_movie_id}:")
    showtimes = client.service.GetShowTimes(movie_id=target_movie_id)
    showtime_list = []
    for s in showtimes:
        print(f"-> ShowTime ID: {s.showtime_id} | Time: {s.time}")
        showtime_list.append(s)

    target_showtime_id = showtime_list[0].showtime_id if len(showtime_list) > 0 else 3

    # test 3: تست رزرو برای زرگل کنعانی
    print(f"\n[TEST 3] Trying to reserve seat 'C1' for 'Zargol Kanani' (Movie: {target_movie_id}, ShowTime: {target_showtime_id}):")
    try:
        response = client.service.ReserveSeat(
            movie_id=target_movie_id, 
            showtime_id=target_showtime_id, 
            seat_number="C1", 
            customer_name="Zargol Kanani"
        )
        print(f"-> Result: {response.status} | Reservation ID: {response.reservation_id}")
        saved_res_id = response.reservation_id
    except Fault as f:
        print(f"-> Unexpected SOAP Fault: {f.message}")
        saved_res_id = None


    # ========================================================
    #                         سناریوهای خطا
    # ========================================================
    print("\n========================================================")
    print("            STARTING SOAP FAULT ERROR TESTS             ")
    print("========================================================")

    # test 4: Duplicate Reservation Error
    print("\n[TEST 4] Error Test: Reserve the SAME seat again (Duplicate Seat):")
    try:
        client.service.ReserveSeat(
            movie_id=target_movie_id, 
            showtime_id=target_showtime_id, 
            seat_number="C1", 
            customer_name="Zargol Kanani"
        )
    except Fault as f:
        print(f"-> SUCCESS (SOAP Fault Received): {f.message}")
        print(f"   [Fault Code: {f.code}]")

    # test 5: Movie Not Found Error
    print("\n[TEST 5] Error Test: Get ShowTimes for an INVALID Movie ID (e.g., 999):")
    try:
        client.service.GetShowTimes(movie_id=999)
    except Fault as f:
        print(f"-> SUCCESS (SOAP Fault Received): {f.message}")
        print(f"   [Fault Code: {f.code}]")

    # test 6: Invalid ShowTime Error
    print("\n[TEST 6] Error Test: Reserve seat with INVALID ShowTime ID (e.g., 888):")
    try:
        client.service.ReserveSeat(movie_id=target_movie_id, showtime_id=888, seat_number="B1", customer_name="Sara")
    except Fault as f:
        print(f"-> SUCCESS (SOAP Fault Received): {f.message}")
        print(f"   [Fault Code: {f.code}]")

    # test 7: Get Non-Existent Reservation Error
    print("\n[TEST 7] Error Test: Get Reservation Info for INVALID ID (e.g., 777):")
    try:
        client.service.GetReservation(reservation_id=777)
    except Fault as f:
        print(f"-> SUCCESS (SOAP Fault Received): {f.message}")
        print(f"   [Fault Code: {f.code}]")


    # ========================================================
    #              تست بخش لغو رزرو موفق و خطا
    # ========================================================
    print("\n========================================================")
    if saved_res_id:
        # test 8: Successful Cancel
        print(f"[TEST 8] Cleanup: Canceling Valid Reservation ID {saved_res_id}:")
        cancel_msg = client.service.CancelReservation(reservation_id=saved_res_id)
        print(f"-> Server Response: {cancel_msg}")

        # test 9: Cancel Non-Existent Reservation Error
        print(f"\n[TEST 9] Error Test: Try to cancel the SAME Reservation ID {saved_res_id} again:")
        try:
            client.service.CancelReservation(reservation_id=saved_res_id)
        except Fault as f:
            print(f"-> SUCCESS (SOAP Fault Received): {f.message}")
            print(f"   [Fault Code: {f.code}]")

if __name__ == '__main__':
    run_tests()