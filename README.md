# 🎬 SOAP Cinema Ticket Reservation System
### سیستم رزرو بلیط سینما مبتنی بر SOAP

This repository contains a **SOAP Web Service** for a cinema ticket reservation system implemented using **Python (Spyne & Flask)** and **SQLite**.

The project was developed as part of the **Enterprise Application Integration (EAI)** course at Yazd University.

این مخزن شامل یک **وب‌سرویس SOAP** برای سیستم رزرو بلیط سینما است که با استفاده از **Python (Spyne و Flask)** و **SQLite** پیاده‌سازی شده است.

این پروژه در قالب درس **یکپارچه‌سازی کاربردهای سازمانی (Enterprise Application Integration)** در دانشگاه یزد توسعه یافته است.

---

## 🌍 Languages

- 🇺🇸 [English](#english)
- 🇮🇷 [فارسی](#فارسی)

---

# English

## 📌 Features

The web service communicates exclusively through the **SOAP protocol**, exchanging requests and responses in XML format.

The following operations are implemented:

| Operation | Description |
|-----------|-------------|
| `GetMovies()` | Returns the list of available movies (ID, title, genre, duration). |
| `GetShowTimes(movieId)` | Returns all available showtimes for a specific movie. |
| `ReserveSeat(movieId, showTimeId, seatNumber, customerName)` | Reserves a seat and returns a reservation ID and status upon success. |
| `CancelReservation(reservationId)` | Cancels an existing reservation and releases the reserved seat. |
| `GetReservation(reservationId)` | Returns detailed information for a reservation. |

---

## ⚠️ SOAP Faults

The service returns custom **SOAP Faults** for business validation errors.

| Fault | Description |
|-------|-------------|
| `Client.MovieNotFound` | Requested movie does not exist. |
| `Client.ShowTimeNotFound` | Showtime does not belong to the selected movie. |
| `Client.SeatAlreadyReserved` | The selected seat has already been reserved. |
| `Client.ReservationNotFound` | Reservation ID does not exist. |

---

## 🛠️ Technology Stack

- Python
- Flask
- Spyne
- Zeep (Client Testing)
- Werkzeug (DispatcherMiddleware)
- SQLite3 (`cinema.db`)

---

# 🚀 Getting Started

## Prerequisites

Install the required dependencies:

```bash
pip install flask spyne lxml zeep
```

---

## Initialize the Database

Create the database schema and insert the sample data.

```bash
python database.py
```

---

## Run the Server

Start the SOAP service.

```bash
python server.py
```

After running the server, the generated WSDL is available at:

```text
http://localhost:8000/soap?wsdl
```

---

## Run the Client Tests

Execute the client test scenarios.

```bash
python client.py
```

---

# فارسی

## 📌 ویژگی‌ها

این وب‌سرویس به طور کامل بر پایه **پروتکل SOAP** طراحی شده و تمامی درخواست‌ها و پاسخ‌ها را در قالب **XML** تبادل می‌کند.

عملیات‌های پیاده‌سازی‌شده عبارت‌اند از:

| عملیات | توضیح |
|--------|-------|
| `GetMovies()` | دریافت فهرست فیلم‌های موجود (شناسه، عنوان، ژانر و مدت زمان) |
| `GetShowTimes(movieId)` | دریافت تمامی سانس‌های یک فیلم |
| `ReserveSeat(movieId, showTimeId, seatNumber, customerName)` | رزرو یک صندلی برای یک سانس و بازگرداندن شناسه رزرو در صورت موفقیت |
| `CancelReservation(reservationId)` | لغو رزرو و آزاد کردن صندلی |
| `GetReservation(reservationId)` | دریافت اطلاعات کامل یک رزرو |

---

## ⚠️ مدیریت خطا (SOAP Fault)

برای خطاهای منطقی سیستم، SOAP Faultهای سفارشی پیاده‌سازی شده‌اند.

| خطا | توضیح |
|------|-------|
| `Client.MovieNotFound` | شناسه فیلم وجود ندارد. |
| `Client.ShowTimeNotFound` | سانس انتخاب‌شده مربوط به فیلم نیست. |
| `Client.SeatAlreadyReserved` | صندلی قبلاً رزرو شده است. |
| `Client.ReservationNotFound` | شناسه رزرو وجود ندارد. |

---

## 🛠️ تکنولوژی‌های استفاده‌شده

- Python
- Flask
- Spyne
- Zeep (برای تست کلاینت)
- Werkzeug (DispatcherMiddleware)
- SQLite3 (`cinema.db`)

---

# 🚀 راه‌اندازی پروژه

## پیش‌نیازها

کتابخانه‌های موردنیاز را نصب کنید.

```bash
pip install flask spyne lxml zeep
```

---

## ایجاد پایگاه داده

برای ایجاد جداول و وارد کردن داده‌های نمونه:

```bash
python database.py
```

---

## اجرای سرور

برای اجرای وب‌سرویس:

```bash
python server.py
```

پس از اجرا، فایل WSDL در آدرس زیر در دسترس خواهد بود:

```text
http://localhost:8000/soap?wsdl
```

---

## اجرای تست‌های کلاینت

برای اجرای سناریوهای تست:

```bash
python client.py
```

---

## 🎓 Course Information

**Course:** Enterprise Application Integration (Spring 2026)

**University:** Yazd University

**Instructor:** Dr. Fariba Namiranian

---

## 💻 Technologies Used

- Python
- SOAP
- XML
- Flask
- Spyne
- SQLite
- Zeep
- WSDL
- SOAP Fault
