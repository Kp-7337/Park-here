"""
Sample data for Smart Parking Management & Navigation System.
Student: PATEL KUSH KETANKUMAR (ADT26COMM0726)
Course: MCA - Semester I
Subject: Data Structure Using Python (26MCAC102)

Contains:
- Master list of 24 parking slots across 4 dedicated zones.
- Initial active parked vehicle sessions.
- Historical completed parking sessions (for revenue analytics).
- Initial waiting queue entries (Standard FIFO and Priority Emergency/VIP).
- Parking facility graph layout connections with path distances in meters.
"""

# ==========================================================
# 1. MASTER PARKING SLOTS (24 SLOTS ACROSS 4 ZONES)
# ==========================================================

parking_slots = [
    # ZONE A: Two-Wheelers / Motorbikes (Hourly Rate: Rs. 20.00)
    {"slot_id": "A-01", "zone": "Zone A", "slot_type": "Two-Wheeler", "hourly_rate": 20.0, "is_occupied": True, "current_parking_id": 1001},
    {"slot_id": "A-02", "zone": "Zone A", "slot_type": "Two-Wheeler", "hourly_rate": 20.0, "is_occupied": True, "current_parking_id": 1002},
    {"slot_id": "A-03", "zone": "Zone A", "slot_type": "Two-Wheeler", "hourly_rate": 20.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "A-04", "zone": "Zone A", "slot_type": "Two-Wheeler", "hourly_rate": 20.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "A-05", "zone": "Zone A", "slot_type": "Two-Wheeler", "hourly_rate": 20.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "A-06", "zone": "Zone A", "slot_type": "Two-Wheeler", "hourly_rate": 20.0, "is_occupied": False, "current_parking_id": None},

    # ZONE B: Sedans & Compact Cars (Hourly Rate: Rs. 40.00)
    {"slot_id": "B-01", "zone": "Zone B", "slot_type": "Sedan", "hourly_rate": 40.0, "is_occupied": True, "current_parking_id": 1003},
    {"slot_id": "B-02", "zone": "Zone B", "slot_type": "Sedan", "hourly_rate": 40.0, "is_occupied": True, "current_parking_id": 1004},
    {"slot_id": "B-03", "zone": "Zone B", "slot_type": "Sedan", "hourly_rate": 40.0, "is_occupied": True, "current_parking_id": 1005},
    {"slot_id": "B-04", "zone": "Zone B", "slot_type": "Sedan", "hourly_rate": 40.0, "is_occupied": True, "current_parking_id": 1006},
    {"slot_id": "B-05", "zone": "Zone B", "slot_type": "Sedan", "hourly_rate": 40.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "B-06", "zone": "Zone B", "slot_type": "Sedan", "hourly_rate": 40.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "B-07", "zone": "Zone B", "slot_type": "Sedan", "hourly_rate": 40.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "B-08", "zone": "Zone B", "slot_type": "Sedan", "hourly_rate": 40.0, "is_occupied": False, "current_parking_id": None},

    # ZONE C: SUVs & Large Vehicles (Hourly Rate: Rs. 60.00)
    {"slot_id": "C-01", "zone": "Zone C", "slot_type": "SUV", "hourly_rate": 60.0, "is_occupied": True, "current_parking_id": 1007},
    {"slot_id": "C-02", "zone": "Zone C", "slot_type": "SUV", "hourly_rate": 60.0, "is_occupied": True, "current_parking_id": 1008},
    {"slot_id": "C-03", "zone": "Zone C", "slot_type": "SUV", "hourly_rate": 60.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "C-04", "zone": "Zone C", "slot_type": "SUV", "hourly_rate": 60.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "C-05", "zone": "Zone C", "slot_type": "SUV", "hourly_rate": 60.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "C-06", "zone": "Zone C", "slot_type": "SUV", "hourly_rate": 60.0, "is_occupied": False, "current_parking_id": None},

    # ZONE D: Electric Vehicles & VIP / Disability Access (Hourly Rate: Rs. 80.00)
    {"slot_id": "D-01", "zone": "Zone D", "slot_type": "Electric Vehicle", "hourly_rate": 80.0, "is_occupied": True, "current_parking_id": 1009},
    {"slot_id": "D-02", "zone": "Zone D", "slot_type": "Electric Vehicle", "hourly_rate": 80.0, "is_occupied": True, "current_parking_id": 1010},
    {"slot_id": "D-03", "zone": "Zone D", "slot_type": "Electric Vehicle", "hourly_rate": 80.0, "is_occupied": False, "current_parking_id": None},
    {"slot_id": "D-04", "zone": "Zone D", "slot_type": "Electric Vehicle", "hourly_rate": 80.0, "is_occupied": False, "current_parking_id": None},
]


# ==========================================================
# 2. ACTIVE PARKED VEHICLES (10 SESSIONS)
# ==========================================================

initial_active_parked = [
    {
        "parking_id": 1001,
        "vehicle_number": "GJ-01-AB-1234",
        "customer_name": "Kush Patel",
        "phone": "9825012345",
        "vehicle_type": "Two-Wheeler",
        "slot_id": "A-01",
        "zone": "Zone A",
        "hourly_rate": 20.0,
        "entry_time": "2026-11-18 08:15:00",
        "priority": 3,
        "status": "Parked"
    },
    {
        "parking_id": 1002,
        "vehicle_number": "GJ-27-XY-9081",
        "customer_name": "Madhav Patel",
        "phone": "9876543210",
        "vehicle_type": "Two-Wheeler",
        "slot_id": "A-02",
        "zone": "Zone A",
        "hourly_rate": 20.0,
        "entry_time": "2026-11-18 08:30:00",
        "priority": 3,
        "status": "Parked"
    },
    {
        "parking_id": 1003,
        "vehicle_number": "GJ-01-EF-4567",
        "customer_name": "Aarav Sharma",
        "phone": "9898123456",
        "vehicle_type": "Sedan",
        "slot_id": "B-01",
        "zone": "Zone B",
        "hourly_rate": 40.0,
        "entry_time": "2026-11-18 09:00:00",
        "priority": 3,
        "status": "Parked"
    },
    {
        "parking_id": 1004,
        "vehicle_number": "MH-02-CD-5678",
        "customer_name": "Pooja Mehta",
        "phone": "9819234567",
        "vehicle_type": "Sedan",
        "slot_id": "B-02",
        "zone": "Zone B",
        "hourly_rate": 40.0,
        "entry_time": "2026-11-18 09:20:00",
        "priority": 3,
        "status": "Parked"
    },
    {
        "parking_id": 1005,
        "vehicle_number": "DL-08-GH-9876",
        "customer_name": "Rohan Verma",
        "phone": "9811345678",
        "vehicle_type": "Sedan",
        "slot_id": "B-03",
        "zone": "Zone B",
        "hourly_rate": 40.0,
        "entry_time": "2026-11-18 09:45:00",
        "priority": 3,
        "status": "Parked"
    },
    {
        "parking_id": 1006,
        "vehicle_number": "KA-03-JK-3421",
        "customer_name": "Ananya Joshi",
        "phone": "9845456789",
        "vehicle_type": "Sedan",
        "slot_id": "B-04",
        "zone": "Zone B",
        "hourly_rate": 40.0,
        "entry_time": "2026-11-18 10:00:00",
        "priority": 3,
        "status": "Parked"
    },
    {
        "parking_id": 1007,
        "vehicle_number": "GJ-06-LM-7890",
        "customer_name": "Vikram Desai",
        "phone": "9824567890",
        "vehicle_type": "SUV",
        "slot_id": "C-01",
        "zone": "Zone C",
        "hourly_rate": 60.0,
        "entry_time": "2026-11-18 10:15:00",
        "priority": 3,
        "status": "Parked"
    },
    {
        "parking_id": 1008,
        "vehicle_number": "RJ-14-PQ-1122",
        "customer_name": "Neha Singhania",
        "phone": "9829678901",
        "vehicle_type": "SUV",
        "slot_id": "C-02",
        "zone": "Zone C",
        "hourly_rate": 60.0,
        "entry_time": "2026-11-18 10:30:00",
        "priority": 3,
        "status": "Parked"
    },
    {
        "parking_id": 1009,
        "vehicle_number": "GJ-01-EV-2024",
        "customer_name": "Rajesh Shah",
        "phone": "9825789012",
        "vehicle_type": "Electric Vehicle",
        "slot_id": "D-01",
        "zone": "Zone D",
        "hourly_rate": 80.0,
        "entry_time": "2026-11-18 10:45:00",
        "priority": 2,
        "status": "Parked"
    },
    {
        "parking_id": 1010,
        "vehicle_number": "GJ-01-AMB-108",
        "customer_name": "City Emergency Care",
        "phone": "9825999108",
        "vehicle_type": "Electric Vehicle",
        "slot_id": "D-02",
        "zone": "Zone D",
        "hourly_rate": 80.0,
        "entry_time": "2026-11-18 11:00:00",
        "priority": 1,
        "status": "Parked"
    }
]


# ==========================================================
# 3. COMPLETED PARKING HISTORY (5 PAST TRANSACTIONS)
# ==========================================================

initial_completed_history = [
    {
        "parking_id": 996,
        "vehicle_number": "GJ-01-RS-4455",
        "customer_name": "Siddharth Dave",
        "phone": "9825112233",
        "vehicle_type": "Sedan",
        "slot_id": "B-05",
        "zone": "Zone B",
        "hourly_rate": 40.0,
        "entry_time": "2026-11-18 06:30:00",
        "exit_time": "2026-11-18 08:30:00",
        "duration_hours": 2.0,
        "total_fee": 80.0,
        "payment_status": "Paid",
        "status": "Completed"
    },
    {
        "parking_id": 997,
        "vehicle_number": "GJ-05-MN-8899",
        "customer_name": "Bhavik Parekh",
        "phone": "9825223344",
        "vehicle_type": "Two-Wheeler",
        "slot_id": "A-03",
        "zone": "Zone A",
        "hourly_rate": 20.0,
        "entry_time": "2026-11-18 07:00:00",
        "exit_time": "2026-11-18 08:45:00",
        "duration_hours": 1.75,
        "total_fee": 35.0,
        "payment_status": "Paid",
        "status": "Completed"
    },
    {
        "parking_id": 998,
        "vehicle_number": "MH-01-AX-9900",
        "customer_name": "Kavita Rao",
        "phone": "9825334455",
        "vehicle_type": "SUV",
        "slot_id": "C-04",
        "zone": "Zone C",
        "hourly_rate": 60.0,
        "entry_time": "2026-11-18 07:30:00",
        "exit_time": "2026-11-18 09:30:00",
        "duration_hours": 2.0,
        "total_fee": 120.0,
        "payment_status": "Paid",
        "status": "Completed"
    },
    {
        "parking_id": 999,
        "vehicle_number": "GJ-27-EV-7700",
        "customer_name": "Tushar Trivedi",
        "phone": "9825445566",
        "vehicle_type": "Electric Vehicle",
        "slot_id": "D-03",
        "zone": "Zone D",
        "hourly_rate": 80.0,
        "entry_time": "2026-11-18 08:00:00",
        "exit_time": "2026-11-18 10:00:00",
        "duration_hours": 2.0,
        "total_fee": 160.0,
        "payment_status": "Paid",
        "status": "Completed"
    },
    {
        "parking_id": 1000,
        "vehicle_number": "DL-03-TC-1212",
        "customer_name": "Manish Kapoor",
        "phone": "9825556677",
        "vehicle_type": "Sedan",
        "slot_id": "B-06",
        "zone": "Zone B",
        "hourly_rate": 40.0,
        "entry_time": "2026-11-18 08:30:00",
        "exit_time": "2026-11-18 10:15:00",
        "duration_hours": 1.75,
        "total_fee": 70.0,
        "payment_status": "Paid",
        "status": "Completed"
    }
]


# ==========================================================
# 4. INITIAL WAITING QUEUE VEHICLES
# ==========================================================

initial_waiting_queue = [
    {
        "vehicle_number": "GJ-01-WQ-8811",
        "customer_name": "Hardik Patel",
        "phone": "9825667788",
        "vehicle_type": "Sedan",
        "priority": 3,
        "wait_since": "2026-11-18 11:05:00"
    },
    {
        "vehicle_number": "MH-12-WQ-9922",
        "customer_name": "Priyanka Soni",
        "phone": "9825778899",
        "vehicle_type": "SUV",
        "priority": 3,
        "wait_since": "2026-11-18 11:10:00"
    }
]

initial_priority_queue = [
    {
        "vehicle": {
            "vehicle_number": "GJ-01-EMS-001",
            "customer_name": "Civil Hospital Paramedic",
            "phone": "9825000108",
            "vehicle_type": "Electric Vehicle",
            "priority": 1,
            "wait_since": "2026-11-18 11:12:00"
        },
        "priority": 1
    },
    {
        "vehicle": {
            "vehicle_number": "GJ-01-VIP-0007",
            "customer_name": "Hon. Commissioner Desk",
            "phone": "9825000007",
            "vehicle_type": "Sedan",
            "priority": 2,
            "wait_since": "2026-11-18 11:14:00"
        },
        "priority": 2
    }
]


# ==========================================================
# 5. PARKING FACILITY NAVIGATION GRAPH CONNECTIONS
# ==========================================================

facility_nodes = [
    ("Main Entrance Gate", "Entrance", "Primary security & RFID boom barrier check"),
    ("Security & Ticket Booth", "Kiosk", "Automated entry ticket dispenser"),
    ("Zone A (Two-Wheelers)", "Zone", "Slots A-01 to A-06 for bikes and scooters"),
    ("Zone B (Sedans & Compact)", "Zone", "Slots B-01 to B-08 for cars"),
    ("Zone C (SUVs & Vans)", "Zone", "Slots C-01 to C-06 for large vehicles"),
    ("Zone D (EV & Priority)", "Zone", "Slots D-01 to D-04 for EV charging & VIP access"),
    ("Elevator & Stairwell Hub", "Facility", "Vertical transit to mall & office floors"),
    ("Automated Payment Kiosk", "Kiosk", "Cashless UPI and card payment terminal"),
    ("Exit Gate 1 (North)", "Exit", "Northbound exit to Ring Road"),
    ("Exit Gate 2 (South)", "Exit", "Southbound exit to City Highway")
]

facility_edges = [
    # Format: (Location 1, Location 2, Distance in Meters)
    ("Main Entrance Gate", "Security & Ticket Booth", 15),
    ("Security & Ticket Booth", "Zone A (Two-Wheelers)", 25),
    ("Security & Ticket Booth", "Zone B (Sedans & Compact)", 40),
    ("Zone A (Two-Wheelers)", "Elevator & Stairwell Hub", 30),
    ("Zone B (Sedans & Compact)", "Zone C (SUVs & Vans)", 35),
    ("Zone B (Sedans & Compact)", "Elevator & Stairwell Hub", 20),
    ("Zone C (SUVs & Vans)", "Zone D (EV & Priority)", 30),
    ("Zone C (SUVs & Vans)", "Automated Payment Kiosk", 45),
    ("Zone D (EV & Priority)", "Automated Payment Kiosk", 25),
    ("Elevator & Stairwell Hub", "Automated Payment Kiosk", 18),
    ("Automated Payment Kiosk", "Exit Gate 1 (North)", 35),
    ("Automated Payment Kiosk", "Exit Gate 2 (South)", 40),
    ("Zone B (Sedans & Compact)", "Exit Gate 1 (North)", 55),
    ("Zone C (SUVs & Vans)", "Exit Gate 2 (South)", 50)
]
