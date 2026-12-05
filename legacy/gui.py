"""
Smart Parking Management & Navigation System - Tkinter GUI
Student Name: PATEL KUSH KETANKUMAR
Roll Number: ADT26COMM0726
Course: MCA - Semester I
Subject: Data Structure Using Python (26MCAC102)

Comprehensive, modern Tkinter GUI implementing:
- Dashboard (Metric KPIs, Live Occupancy, Quick Actions)
- Parking Slots (Display, Add, Update, Delete, Filter, Bubble Sort)
- Park Vehicle (Entry Form, Auto/Manual Allocation, Pass Generation, Priority Routing)
- Vehicle Exit & Billing (Duration & Fee Calculation, Invoice, Auto Queue Reassignment, Undo Stack)
- Waiting Queues (FIFO Queue & Priority Emergency/VIP Queue Management)
- Search & BST Explorer (Logarithmic BST Lookup, Path Visualizer, Inorder Traversal, Linear Search)
- Facility Navigation (Canvas Map Visualizer, BFS & DFS Traversals, Dijkstra Shortest Path)
- Reports & Analytics (Financial Breakdown, Session History, Insertion Sort)
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import datetime

from data.sample_data import (
    parking_slots,
    initial_active_parked,
    initial_completed_history,
    initial_waiting_queue,
    initial_priority_queue,
    facility_nodes,
    facility_edges
)
from structure.linked_list import ActiveParkingLinkedList
from structure.queue import VehicleQueue
from structure.priority_queue import PriorityVehicleQueue
from structure.stack import ParkingOperationStack
from structure.binary_search_tree import BinarySearchTree
from structure.graph import ParkingNavigationGraph

from parking.parking_functions import (
    find_slot_by_id,
    add_parking_slot,
    update_parking_slot,
    delete_parking_slot,
    get_available_slots,
    get_occupied_slots,
    calculate_parking_fee,
    allocate_slot,
    release_slot,
    get_system_summary
)
from parking.search_sort import (
    linear_search_slot_by_id,
    linear_search_record_by_vehicle,
    linear_search_record_by_id,
    binary_search_slot_by_id,
    binary_search_record_by_id,
    bubble_sort_slots,
    insertion_sort_records_by_duration,
    insertion_sort_records_by_vehicle_no,
    insertion_sort_records_by_id
)


# ==========================================================
# GLOBAL STATE & DATA STRUCTURE INSTANCES
# ==========================================================

active_slots = [s.copy() for s in parking_slots]
completed_history = [h.copy() for h in initial_completed_history]

active_linked_list = ActiveParkingLinkedList()
waiting_fifo_queue = VehicleQueue()
priority_vehicle_queue = PriorityVehicleQueue()
undo_operation_stack = ParkingOperationStack()
parking_bst_index = BinarySearchTree()
facility_navigation_graph = ParkingNavigationGraph()


def initialize_data_structures():
    """Populate data structures from sample data."""
    # Active records
    for rec in initial_active_parked:
        active_linked_list.add_record(rec)
        parking_bst_index.insert(rec["parking_id"], rec)

    # Waiting queues
    for w in initial_waiting_queue:
        waiting_fifo_queue.enqueue(w.copy())

    for pq_item in initial_priority_queue:
        priority_vehicle_queue.enqueue(pq_item["vehicle"].copy(), pq_item["priority"])

    # Facility graph
    for name, ntype, desc in facility_nodes:
        facility_navigation_graph.add_location(name, ntype, desc)
    for loc1, loc2, dist in facility_edges:
        facility_navigation_graph.add_path(loc1, loc2, dist, bidirectional=True)


initialize_data_structures()


# ==========================================================
# TKINTER GUI APPLICATION CLASS
# ==========================================================

class SmartParkingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Parking Management & Navigation System - PATEL KUSH KETANKUMAR (ADT26COMM0726)")
        self.root.geometry("1240 exposed" if False else "1280x760")
        self.root.minsize(1080, 680)
        self.root.configure(bg="#0f172a")

        self.setup_styles()
        self.build_header()
        self.build_tabs()
        self.refresh_all_views()

    def setup_styles(self):
        """Configure modern dark ttk styles."""
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Palette definition
        # Dark Navy: #0f172a, Slate Card: #1e293b, Slate Hover: #334155
        # Emerald Accent: #10b981, Amber Accent: #f59e0b, Sky Blue: #38bdf8
        self.style.configure(".", background="#0f172a", foreground="#f8fafc", font=("Segoe UI", 10))

        # Notebook tabs
        self.style.configure("TNotebook", background="#0f172a", borderwidth=0)
        self.style.configure("TNotebook.Tab", background="#1e293b", foreground="#94a3b8",
                             padding=[14, 8], font=("Segoe UI", 10, "bold"))
        self.style.map("TNotebook.Tab",
                       background=[("selected", "#0284c7"), ("active", "#334155")],
                       foreground=[("selected", "#ffffff"), ("active", "#f8fafc")])

        # Treeview
        self.style.configure("Treeview",
                             background="#1e293b",
                             foreground="#f8fafc",
                             fieldbackground="#1e293b",
                             rowheight=26,
                             font=("Segoe UI", 9))
        self.style.configure("Treeview.Heading",
                             background="#334155",
                             foreground="#38bdf8",
                             relief="flat",
                             font=("Segoe UI", 10, "bold"))
        self.style.map("Treeview",
                       background=[("selected", "#0284c7")],
                       foreground=[("selected", "#ffffff")])

        # Buttons
        self.style.configure("Primary.TButton", background="#0284c7", foreground="#ffffff",
                             font=("Segoe UI", 10, "bold"), padding=[12, 6])
        self.style.map("Primary.TButton", background=[("active", "#0369a1")])

        self.style.configure("Success.TButton", background="#059669", foreground="#ffffff",
                             font=("Segoe UI", 10, "bold"), padding=[12, 6])
        self.style.map("Success.TButton", background=[("active", "#047857")])

        self.style.configure("Warning.TButton", background="#d97706", foreground="#ffffff",
                             font=("Segoe UI", 10, "bold"), padding=[12, 6])
        self.style.map("Warning.TButton", background=[("active", "#b45309")])

        self.style.configure("Danger.TButton", background="#dc2626", foreground="#ffffff",
                             font=("Segoe UI", 10, "bold"), padding=[12, 6])
        self.style.map("Danger.TButton", background=[("active", "#b91c1c")])

    def build_header(self):
        """Top banner with student details and title."""
        header_frame = tk.Frame(self.root, bg="#1e293b", height=75)
        header_frame.pack(side="top", fill="x")

        title_lbl = tk.Label(
            header_frame,
            text="🅿️ SMART PARKING MANAGEMENT & NAVIGATION SYSTEM",
            font=("Segoe UI", 16, "bold"),
            fg="#f8fafc",
            bg="#1e293b"
        )
        title_lbl.pack(anchor="w", padx=25, pady=(8, 2))

        sub_lbl = tk.Label(
            header_frame,
            text="Student: PATEL KUSH KETANKUMAR  |  Roll No: ADT26COMM0726  |  MCA Semester I - Data Structure Using Python (26MCAC102)",
            font=("Segoe UI", 10),
            fg="#38bdf8",
            bg="#1e293b"
        )
        sub_lbl.pack(anchor="w", padx=25, pady=(0, 8))

    def build_tabs(self):
        """Create notebook tabs for application modules."""
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=10)

        # 1. Dashboard
        self.tab_dash = tk.Frame(self.notebook, bg="#0f172a")
        self.notebook.add(self.tab_dash, text="  📊 Dashboard  ")
        self.build_dashboard_tab()

        # 2. Parking Slots
        self.tab_slots = tk.Frame(self.notebook, bg="#0f172a")
        self.notebook.add(self.tab_slots, text="  🅿️ Parking Slots  ")
        self.build_slots_tab()

        # 3. Park Vehicle (Entry)
        self.tab_entry = tk.Frame(self.notebook, bg="#0f172a")
        self.notebook.add(self.tab_entry, text="  🚗 Park Vehicle (Entry)  ")
        self.build_entry_tab()

        # 4. Vehicle Exit & Billing
        self.tab_exit = tk.Frame(self.notebook, bg="#0f172a")
        self.notebook.add(self.tab_exit, text="  💳 Exit & Billing  ")
        self.build_exit_tab()

        # 5. Waiting & Priority Queues
        self.tab_queues = tk.Frame(self.notebook, bg="#0f172a")
        self.notebook.add(self.tab_queues, text="  ⏳ Waiting Queues  ")
        self.build_queues_tab()

        # 6. Search & BST Explorer
        self.tab_search = tk.Frame(self.notebook, bg="#0f172a")
        self.notebook.add(self.tab_search, text="  🔍 Search & BST  ")
        self.build_search_tab()

        # 7. Facility Navigation (Graph)
        self.tab_nav = tk.Frame(self.notebook, bg="#0f172a")
        self.notebook.add(self.tab_nav, text="  🗺️ Facility Navigation  ")
        self.build_navigation_tab()

        # 8. Reports & History
        self.tab_reports = tk.Frame(self.notebook, bg="#0f172a")
        self.notebook.add(self.tab_reports, text="  📈 Reports & History  ")
        self.build_reports_tab()

    # ==========================================================
    # TAB 1: DASHBOARD
    # ==========================================================
    def build_dashboard_tab(self):
        # KPI Card Container
        kpi_frame = tk.Frame(self.tab_dash, bg="#0f172a")
        kpi_frame.pack(fill="x", padx=10, pady=15)

        self.kpi_cards = {}
        cards_config = [
            ("total_slots", "TOTAL SLOTS", "24", "#0284c7"),
            ("avail_slots", "AVAILABLE SLOTS", "14", "#10b981"),
            ("occ_slots", "OCCUPIED SLOTS", "10", "#f43f5e"),
            ("waiting_total", "WAITING QUEUE", "4", "#f59e0b"),
            ("total_revenue", "TOTAL REVENUE", "Rs. 465.00", "#8b5cf6")
        ]

        for idx, (cid, title, val, col) in enumerate(cards_config):
            card = tk.Frame(kpi_frame, bg="#1e293b", bd=0, highlightbackground=col, highlightthickness=2)
            card.pack(side="left", fill="both", expand=True, padx=6)

            t_lbl = tk.Label(card, text=title, font=("Segoe UI", 9, "bold"), fg="#94a3b8", bg="#1e293b")
            t_lbl.pack(anchor="w", padx=15, pady=(12, 4))

            v_lbl = tk.Label(card, text=val, font=("Segoe UI", 18, "bold"), fg="#f8fafc", bg="#1e293b")
            v_lbl.pack(anchor="w", padx=15, pady=(0, 12))

            self.kpi_cards[cid] = v_lbl

        # Main Body: Split into Active Parked Vehicles and Quick Activity / Occupancy
        body_frame = tk.Frame(self.tab_dash, bg="#0f172a")
        body_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Left Column: Active Parked Vehicles (Linked List Live View)
        left_col = tk.LabelFrame(
            body_frame,
            text=" 🚗 Currently Parked Vehicles (Singly Linked List) ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 6))

        cols = ("id", "plate", "slot", "type", "driver", "entry")
        self.dash_tree = ttk.Treeview(left_col, columns=cols, show="headings", height=12)
        self.dash_tree.heading("id", text="ID")
        self.dash_tree.heading("plate", text="License Plate")
        self.dash_tree.heading("slot", text="Slot")
        self.dash_tree.heading("type", text="Category")
        self.dash_tree.heading("driver", text="Driver / Owner")
        self.dash_tree.heading("entry", text="Entry Time")

        self.dash_tree.column("id", width=55, anchor="center")
        self.dash_tree.column("plate", width=120, anchor="center")
        self.dash_tree.column("slot", width=65, anchor="center")
        self.dash_tree.column("type", width=110, anchor="center")
        self.dash_tree.column("driver", width=120)
        self.dash_tree.column("entry", width=140, anchor="center")

        dash_scroll = ttk.Scrollbar(left_col, orient="vertical", command=self.dash_tree.yview)
        self.dash_tree.configure(yscrollcommand=dash_scroll.set)
        self.dash_tree.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        dash_scroll.pack(side="right", fill="y", pady=6)

        # Right Column: Live Zone Occupancy & Quick Operation Buttons
        right_col = tk.Frame(body_frame, bg="#0f172a", width=360)
        right_col.pack(side="right", fill="both", padx=(6, 0))

        # Zone Occupancy Card
        occ_card = tk.LabelFrame(
            right_col,
            text=" 🅿️ Zone Occupancy Breakdown ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        occ_card.pack(fill="x", pady=(0, 10))

        self.zone_progress_labels = {}
        zones_info = [
            ("Zone A", "Two-Wheelers (6 Slots, Rs.20/hr)"),
            ("Zone B", "Sedans & Cars (8 Slots, Rs.40/hr)"),
            ("Zone C", "SUVs & Large (6 Slots, Rs.60/hr)"),
            ("Zone D", "EV & Priority (4 Slots, Rs.80/hr)")
        ]
        for zname, zdesc in zones_info:
            z_row = tk.Frame(occ_card, bg="#1e293b")
            z_row.pack(fill="x", padx=12, pady=4)

            lbl_t = tk.Label(z_row, text=f"{zname}: {zdesc}", font=("Segoe UI", 9), fg="#e2e8f0", bg="#1e293b")
            lbl_t.pack(anchor="w")

            lbl_stat = tk.Label(z_row, text="Occupancy: --", font=("Segoe UI", 9, "bold"), fg="#10b981", bg="#1e293b")
            lbl_stat.pack(anchor="w")
            self.zone_progress_labels[zname] = lbl_stat

        # Quick Actions Card
        qa_card = tk.LabelFrame(
            right_col,
            text=" ⚡ Quick System Actions ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        qa_card.pack(fill="both", expand=True)

        btn_qa1 = ttk.Button(qa_card, text="➕ Park Arriving Vehicle", style="Success.TButton",
                             command=lambda: self.notebook.select(self.tab_entry))
        btn_qa1.pack(fill="x", padx=15, pady=(15, 6))

        btn_qa2 = ttk.Button(qa_card, text="💳 Process Vehicle Exit & Bill", style="Warning.TButton",
                             command=lambda: self.notebook.select(self.tab_exit))
        btn_qa2.pack(fill="x", padx=15, pady=6)

        btn_qa3 = ttk.Button(qa_card, text="🗺️ View Navigation Map", style="Primary.TButton",
                             command=lambda: self.notebook.select(self.tab_nav))
        btn_qa3.pack(fill="x", padx=15, pady=6)

        btn_qa4 = ttk.Button(qa_card, text="🔄 Refresh All Metrics", style="Primary.TButton",
                             command=self.refresh_all_views)
        btn_qa4.pack(fill="x", padx=15, pady=6)

    # ==========================================================
    # TAB 2: PARKING SLOTS MANAGEMENT
    # ==========================================================
    def build_slots_tab(self):
        container = tk.Frame(self.tab_slots, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Left: Slot Table and Filters
        left_f = tk.LabelFrame(
            container,
            text=" 🅿️ Registered Parking Slots (Master List) ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        left_f.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Filter bar
        filter_bar = tk.Frame(left_f, bg="#1e293b")
        filter_bar.pack(fill="x", padx=8, pady=6)

        tk.Label(filter_bar, text="Filter Zone:", font=("Segoe UI", 9), fg="#94a3b8", bg="#1e293b").pack(side="left", padx=4)
        self.slot_filter_var = tk.StringVar(value="All Zones")
        cb_filter = ttk.Combobox(filter_bar, textvariable=self.slot_filter_var,
                                 values=["All Zones", "Zone A", "Zone B", "Zone C", "Zone D"],
                                 width=12, state="readonly")
        cb_filter.pack(side="left", padx=4)
        cb_filter.bind("<<ComboboxSelected>>", lambda e: self.populate_slots_tree())

        tk.Label(filter_bar, text="Status:", font=("Segoe UI", 9), fg="#94a3b8", bg="#1e293b").pack(side="left", padx=(10, 4))
        self.status_filter_var = tk.StringVar(value="All")
        cb_stat = ttk.Combobox(filter_bar, textvariable=self.status_filter_var,
                               values=["All", "Available Only", "Occupied Only"],
                               width=14, state="readonly")
        cb_stat.pack(side="left", padx=4)
        cb_stat.bind("<<ComboboxSelected>>", lambda e: self.populate_slots_tree())

        btn_sort_id = ttk.Button(filter_bar, text="Bubble Sort: Slot ID", command=self.gui_sort_slots_by_id)
        btn_sort_id.pack(side="right", padx=4)

        btn_sort_rate = ttk.Button(filter_bar, text="Bubble Sort: Rate", command=self.gui_sort_slots_by_rate)
        btn_sort_rate.pack(side="right", padx=4)

        # Slot Treeview
        cols = ("slot_id", "zone", "type", "rate", "status", "parking_id")
        self.slots_tree = ttk.Treeview(left_f, columns=cols, show="headings", height=16)
        self.slots_tree.heading("slot_id", text="Slot ID")
        self.slots_tree.heading("zone", text="Zone")
        self.slots_tree.heading("type", text="Category")
        self.slots_tree.heading("rate", text="Rate (Rs/hr)")
        self.slots_tree.heading("status", text="Availability")
        self.slots_tree.heading("parking_id", text="Current Session")

        self.slots_tree.column("slot_id", width=80, anchor="center")
        self.slots_tree.column("zone", width=90, anchor="center")
        self.slots_tree.column("type", width=140, anchor="center")
        self.slots_tree.column("rate", width=90, anchor="center")
        self.slots_tree.column("status", width=110, anchor="center")
        self.slots_tree.column("parking_id", width=110, anchor="center")

        sl_scroll = ttk.Scrollbar(left_f, orient="vertical", command=self.slots_tree.yview)
        self.slots_tree.configure(yscrollcommand=sl_scroll.set)
        self.slots_tree.pack(side="left", fill="both", expand=True, padx=8, pady=(0, 8))
        sl_scroll.pack(side="right", fill="y", pady=(0, 8))

        # Right: Add / Update / Delete Slot Form
        right_f = tk.LabelFrame(
            container,
            text=" ⚙️ Manage Slot Configuration ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold"),
            width=320
        )
        right_f.pack(side="right", fill="both", padx=(0, 0))

        tk.Label(right_f, text="Slot Identifier (e.g. D-05):", font=("Segoe UI", 9), fg="#94a3b8", bg="#1e293b").pack(anchor="w", padx=15, pady=(12, 2))
        self.entry_slot_id = ttk.Entry(right_f, font=("Segoe UI", 10))
        self.entry_slot_id.pack(fill="x", padx=15, pady=(0, 8))

        tk.Label(right_f, text="Zone:", font=("Segoe UI", 9), fg="#94a3b8", bg="#1e293b").pack(anchor="w", padx=15, pady=(4, 2))
        self.cb_zone = ttk.Combobox(right_f, values=["Zone A", "Zone B", "Zone C", "Zone D"], font=("Segoe UI", 10), state="readonly")
        self.cb_zone.set("Zone B")
        self.cb_zone.pack(fill="x", padx=15, pady=(0, 8))

        tk.Label(right_f, text="Vehicle Category:", font=("Segoe UI", 9), fg="#94a3b8", bg="#1e293b").pack(anchor="w", padx=15, pady=(4, 2))
        self.cb_slot_vtype = ttk.Combobox(
            right_f,
            values=["Two-Wheeler", "Sedan", "SUV", "Electric Vehicle"],
            font=("Segoe UI", 10),
            state="readonly"
        )
        self.cb_slot_vtype.set("Sedan")
        self.cb_slot_vtype.pack(fill="x", padx=15, pady=(0, 8))

        tk.Label(right_f, text="Hourly Rate (Rs.):", font=("Segoe UI", 9), fg="#94a3b8", bg="#1e293b").pack(anchor="w", padx=15, pady=(4, 2))
        self.entry_slot_rate = ttk.Entry(right_f, font=("Segoe UI", 10))
        self.entry_slot_rate.insert(0, "40.0")
        self.entry_slot_rate.pack(fill="x", padx=15, pady=(0, 15))

        btn_add = ttk.Button(right_f, text="➕ Add New Slot", style="Success.TButton", command=self.gui_add_slot)
        btn_add.pack(fill="x", padx=15, pady=4)

        btn_update = ttk.Button(right_f, text="✏️ Update Selected Slot", style="Primary.TButton", command=self.gui_update_slot)
        btn_update.pack(fill="x", padx=15, pady=4)

        btn_delete = ttk.Button(right_f, text="🗑️ Delete Selected Slot", style="Danger.TButton", command=self.gui_delete_slot)
        btn_delete.pack(fill="x", padx=15, pady=4)

    # ==========================================================
    # TAB 3: PARK VEHICLE (ENTRY)
    # ==========================================================
    def build_entry_tab(self):
        container = tk.Frame(self.tab_entry, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Form Column
        form_card = tk.LabelFrame(
            container,
            text=" 📝 Vehicle Arrival & Parking Registration ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        form_card.pack(side="left", fill="both", expand=True, padx=(0, 10))

        tk.Label(form_card, text="Vehicle License Plate Number (e.g. GJ-01-AB-1234):",
                 font=("Segoe UI", 9, "bold"), fg="#e2e8f0", bg="#1e293b").pack(anchor="w", padx=20, pady=(15, 2))
        self.entry_plate = ttk.Entry(form_card, font=("Segoe UI", 11))
        self.entry_plate.pack(fill="x", padx=20, pady=(0, 10))

        tk.Label(form_card, text="Driver / Customer Full Name:",
                 font=("Segoe UI", 9, "bold"), fg="#e2e8f0", bg="#1e293b").pack(anchor="w", padx=20, pady=(4, 2))
        self.entry_cname = ttk.Entry(form_card, font=("Segoe UI", 11))
        self.entry_cname.pack(fill="x", padx=20, pady=(0, 10))

        tk.Label(form_card, text="Contact Phone Number:",
                 font=("Segoe UI", 9, "bold"), fg="#e2e8f0", bg="#1e293b").pack(anchor="w", padx=20, pady=(4, 2))
        self.entry_phone = ttk.Entry(form_card, font=("Segoe UI", 11))
        self.entry_phone.pack(fill="x", padx=20, pady=(0, 10))

        tk.Label(form_card, text="Vehicle Category / Type:",
                 font=("Segoe UI", 9, "bold"), fg="#e2e8f0", bg="#1e293b").pack(anchor="w", padx=20, pady=(4, 2))
        self.cb_vtype = ttk.Combobox(
            form_card,
            values=["Two-Wheeler", "Sedan", "SUV", "Electric Vehicle"],
            font=("Segoe UI", 11),
            state="readonly"
        )
        self.cb_vtype.set("Sedan")
        self.cb_vtype.pack(fill="x", padx=20, pady=(0, 10))

        tk.Label(form_card, text="Priority Status Tier:",
                 font=("Segoe UI", 9, "bold"), fg="#e2e8f0", bg="#1e293b").pack(anchor="w", padx=20, pady=(4, 2))
        self.cb_priority = ttk.Combobox(
            form_card,
            values=["Priority 3 - Standard Regular Customer",
                    "Priority 2 - VIP / Staff / Disability",
                    "Priority 1 - Emergency (Ambulance, Fire, Police)"],
            font=("Segoe UI", 10),
            state="readonly"
        )
        self.cb_priority.set("Priority 3 - Standard Regular Customer")
        self.cb_priority.pack(fill="x", padx=20, pady=(0, 15))

        btn_park = ttk.Button(form_card, text="🚗 Allocate Slot & Issue Ticket", style="Success.TButton",
                              command=self.gui_park_vehicle)
        btn_park.pack(fill="x", padx=20, pady=(5, 10))

        # Right Column: Instant Parking Ticket / Pass Display
        receipt_card = tk.LabelFrame(
            container,
            text=" 🎫 Generated Parking Ticket ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold"),
            width=420
        )
        receipt_card.pack(side="right", fill="both", padx=(0, 0))

        self.txt_ticket = tk.Text(receipt_card, bg="#0f172a", fg="#38bdf8",
                                  font=("Consolas", 10), width=42, height=20, relief="flat", padx=12, pady=12)
        self.txt_ticket.pack(fill="both", expand=True, padx=10, pady=10)
        self.txt_ticket.insert("1.0", "--- PARKING TICKET PREVIEW ---\n\nNo vehicle parked yet.\nFill the form on the left and click 'Allocate Slot & Issue Ticket'.")
        self.txt_ticket.configure(state="disabled")

    # ==========================================================
    # TAB 4: VEHICLE EXIT & BILLING
    # ==========================================================
    def build_exit_tab(self):
        container = tk.Frame(self.tab_exit, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Left Column: Exit Selection & Action
        left_f = tk.LabelFrame(
            container,
            text=" 💳 Process Vehicle Exit ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        left_f.pack(side="left", fill="both", expand=True, padx=(0, 10))

        tk.Label(left_f, text="Select Active Parked Vehicle to Exit:",
                 font=("Segoe UI", 10, "bold"), fg="#e2e8f0", bg="#1e293b").pack(anchor="w", padx=15, pady=(15, 6))

        cols = ("id", "plate", "slot", "driver", "entry", "rate")
        self.exit_tree = ttk.Treeview(left_f, columns=cols, show="headings", height=10)
        self.exit_tree.heading("id", text="ID")
        self.exit_tree.heading("plate", text="License Plate")
        self.exit_tree.heading("slot", text="Slot")
        self.exit_tree.heading("driver", text="Driver")
        self.exit_tree.heading("entry", text="Entry Time")
        self.exit_tree.heading("rate", text="Rate/hr")

        self.exit_tree.column("id", width=55, anchor="center")
        self.exit_tree.column("plate", width=120, anchor="center")
        self.exit_tree.column("slot", width=65, anchor="center")
        self.exit_tree.column("driver", width=120)
        self.exit_tree.column("entry", width=140, anchor="center")
        self.exit_tree.column("rate", width=75, anchor="center")

        ex_scroll = ttk.Scrollbar(left_f, orient="vertical", command=self.exit_tree.yview)
        self.exit_tree.configure(yscrollcommand=ex_scroll.set)
        self.exit_tree.pack(side="left", fill="both", expand=True, padx=10, pady=6)
        ex_scroll.pack(side="right", fill="y", pady=6)

        btn_frame = tk.Frame(left_f, bg="#1e293b")
        btn_frame.pack(side="bottom", fill="x", padx=15, pady=15)

        btn_checkout = ttk.Button(btn_frame, text="💳 Calculate Bill & Check Out", style="Warning.TButton",
                                  command=self.gui_exit_vehicle)
        btn_checkout.pack(side="left", fill="x", expand=True, padx=(0, 8))

        btn_undo = ttk.Button(btn_frame, text="↩️ Undo Last Operation (Stack)", style="Primary.TButton",
                              command=self.gui_undo_action)
        btn_undo.pack(side="right", padx=(8, 0))

        # Right Column: Invoice / Bill Display
        bill_card = tk.LabelFrame(
            container,
            text=" 🧾 Exit Invoice Receipt ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold"),
            width=420
        )
        bill_card.pack(side="right", fill="both", padx=(0, 0))

        self.txt_bill = tk.Text(bill_card, bg="#0f172a", fg="#10b981",
                                font=("Consolas", 10), width=42, height=20, relief="flat", padx=12, pady=12)
        self.txt_bill.pack(fill="both", expand=True, padx=10, pady=10)
        self.txt_bill.insert("1.0", "--- EXIT BILL RECEIPT ---\n\nSelect a vehicle from the active list on the left and click 'Calculate Bill & Check Out'.")
        self.txt_bill.configure(state="disabled")

    # ==========================================================
    # TAB 5: WAITING & PRIORITY QUEUES
    # ==========================================================
    def build_queues_tab(self):
        container = tk.Frame(self.tab_queues, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Upper Frame: Priority Queue (Emergency / VIP)
        prio_f = tk.LabelFrame(
            container,
            text=" 🚨 Priority Waiting Queue (Emergency Rank 1 & VIP Rank 2) ",
            bg="#1e293b",
            fg="#f43f5e",
            font=("Segoe UI", 10, "bold")
        )
        prio_f.pack(fill="both", expand=True, pady=(0, 8))

        cols_p = ("rank", "plate", "driver", "phone", "type", "since")
        self.pq_tree = ttk.Treeview(prio_f, columns=cols_p, show="headings", height=5)
        self.pq_tree.heading("rank", text="Priority Tier")
        self.pq_tree.heading("plate", text="License Plate")
        self.pq_tree.heading("driver", text="Requester / Driver")
        self.pq_tree.heading("phone", text="Phone")
        self.pq_tree.heading("type", text="Category")
        self.pq_tree.heading("since", text="Waiting Since")

        self.pq_tree.column("rank", width=140, anchor="center")
        self.pq_tree.column("plate", width=120, anchor="center")
        self.pq_tree.column("driver", width=140)
        self.pq_tree.column("phone", width=110, anchor="center")
        self.pq_tree.column("type", width=110, anchor="center")
        self.pq_tree.column("since", width=140, anchor="center")

        self.pq_tree.pack(side="left", fill="both", expand=True, padx=8, pady=8)

        pq_btn_f = tk.Frame(prio_f, bg="#1e293b")
        pq_btn_f.pack(side="right", fill="y", padx=8, pady=8)

        btn_admit_pq = ttk.Button(pq_btn_f, text="Admit Priority Vehicle", style="Success.TButton",
                                  command=self.gui_admit_priority)
        btn_admit_pq.pack(fill="x", pady=4)

        btn_del_pq = ttk.Button(pq_btn_f, text="Cancel Priority Entry", style="Danger.TButton",
                                command=self.gui_cancel_priority)
        btn_del_pq.pack(fill="x", pady=4)

        # Lower Frame: FIFO Standard Waiting Queue
        fifo_f = tk.LabelFrame(
            container,
            text=" ⏳ Standard FIFO Waiting Queue (First-In, First-Out Arrival Sequence) ",
            bg="#1e293b",
            fg="#f59e0b",
            font=("Segoe UI", 10, "bold")
        )
        fifo_f.pack(fill="both", expand=True, pady=(8, 0))

        cols_q = ("pos", "plate", "driver", "phone", "type", "since")
        self.wq_tree = ttk.Treeview(fifo_f, columns=cols_q, show="headings", height=6)
        self.wq_tree.heading("pos", text="Queue Pos")
        self.wq_tree.heading("plate", text="License Plate")
        self.wq_tree.heading("driver", text="Customer Name")
        self.wq_tree.heading("phone", text="Phone")
        self.wq_tree.heading("type", text="Category")
        self.wq_tree.heading("since", text="Waiting Since")

        self.wq_tree.column("pos", width=80, anchor="center")
        self.wq_tree.column("plate", width=120, anchor="center")
        self.wq_tree.column("driver", width=140)
        self.wq_tree.column("phone", width=110, anchor="center")
        self.wq_tree.column("type", width=110, anchor="center")
        self.wq_tree.column("since", width=140, anchor="center")

        self.wq_tree.pack(side="left", fill="both", expand=True, padx=8, pady=8)

        wq_btn_f = tk.Frame(fifo_f, bg="#1e293b")
        wq_btn_f.pack(side="right", fill="y", padx=8, pady=8)

        btn_admit_wq = ttk.Button(wq_btn_f, text="Admit Front Vehicle (FIFO)", style="Success.TButton",
                                  command=self.gui_admit_fifo)
        btn_admit_wq.pack(fill="x", pady=4)

        btn_del_wq = ttk.Button(wq_btn_f, text="Remove from Queue", style="Danger.TButton",
                                command=self.gui_cancel_fifo)
        btn_del_wq.pack(fill="x", pady=4)

    # ==========================================================
    # TAB 6: SEARCH & BST EXPLORER
    # ==========================================================
    def build_search_tab(self):
        container = tk.Frame(self.tab_search, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Top Control & Input Card
        top_card = tk.LabelFrame(
            container,
            text=" 🔍 Search Parking Records (BST O(log n) vs Linear Search O(n)) ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        top_card.pack(fill="x", pady=(0, 10))

        row1 = tk.Frame(top_card, bg="#1e293b")
        row1.pack(fill="x", padx=15, pady=10)

        tk.Label(row1, text="Search by Parking ID (BST):", font=("Segoe UI", 10, "bold"), fg="#e2e8f0", bg="#1e293b").pack(side="left", padx=4)
        self.entry_bst_id = ttk.Entry(row1, font=("Segoe UI", 10), width=15)
        self.entry_bst_id.pack(side="left", padx=6)
        self.entry_bst_id.insert(0, "1007")

        btn_bst = ttk.Button(row1, text="⚡ BST Lookup (Logarithmic)", style="Primary.TButton",
                             command=self.gui_bst_search)
        btn_bst.pack(side="left", padx=6)

        tk.Label(row1, text="Search by Vehicle Plate (Linear):", font=("Segoe UI", 10, "bold"), fg="#e2e8f0", bg="#1e293b").pack(side="left", padx=(25, 4))
        self.entry_linear_plate = ttk.Entry(row1, font=("Segoe UI", 10), width=18)
        self.entry_linear_plate.pack(side="left", padx=6)
        self.entry_linear_plate.insert(0, "MH-02-CD-5678")

        btn_linear = ttk.Button(row1, text="🔎 Linear Search", style="Warning.TButton",
                                command=self.gui_linear_search)
        btn_linear.pack(side="left", padx=6)

        btn_inorder = ttk.Button(row1, text="📜 BST Inorder Traversal", style="Success.TButton",
                                 command=self.gui_bst_inorder)
        btn_inorder.pack(side="right", padx=6)

        # Middle Frame: Split into Search Output and Inorder Sorted Table
        mid_frame = tk.Frame(container, bg="#0f172a")
        mid_frame.pack(fill="both", expand=True)

        # Left: Search Results & Algorithm Comparison Box
        left_res = tk.LabelFrame(
            mid_frame,
            text=" 📊 Algorithm Execution & Step-by-Step Path Analysis ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        left_res.pack(side="left", fill="both", expand=True, padx=(0, 6))

        self.txt_search_res = tk.Text(left_res, bg="#0f172a", fg="#f8fafc",
                                      font=("Consolas", 10), relief="flat", padx=12, pady=12)
        self.txt_search_res.pack(fill="both", expand=True, padx=8, pady=8)
        self.txt_search_res.insert("1.0", "--- SEARCH COMPARISON ENGINE ---\n\nEnter a Parking ID or Vehicle License Plate above to compare Binary Search Tree lookup vs Linear Search.")

        # Right: Sorted Parking Records (Inorder View)
        right_inorder = tk.LabelFrame(
            mid_frame,
            text=" 🌳 Sorted Parking ID Index (Inorder Traversal) ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold"),
            width=480
        )
        right_inorder.pack(side="right", fill="both", padx=(6, 0))

        cols_in = ("pid", "plate", "slot", "driver")
        self.inorder_tree = ttk.Treeview(right_inorder, columns=cols_in, show="headings", height=12)
        self.inorder_tree.heading("pid", text="ID (Key)")
        self.inorder_tree.heading("plate", text="License Plate")
        self.inorder_tree.heading("slot", text="Slot")
        self.inorder_tree.heading("driver", text="Driver")

        self.inorder_tree.column("pid", width=70, anchor="center")
        self.inorder_tree.column("plate", width=120, anchor="center")
        self.inorder_tree.column("slot", width=70, anchor="center")
        self.inorder_tree.column("driver", width=140)

        in_scroll = ttk.Scrollbar(right_inorder, orient="vertical", command=self.inorder_tree.yview)
        self.inorder_tree.configure(yscrollcommand=in_scroll.set)
        self.inorder_tree.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        in_scroll.pack(side="right", fill="y", pady=6)

    # ==========================================================
    # TAB 7: FACILITY NAVIGATION (GRAPH)
    # ==========================================================
    def build_navigation_tab(self):
        container = tk.Frame(self.tab_nav, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Controls Bar
        ctrl_bar = tk.LabelFrame(
            container,
            text=" 🗺️ Smart Facility Route Planner (Graph Algorithms) ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        ctrl_bar.pack(fill="x", pady=(0, 10))

        c_row = tk.Frame(ctrl_bar, bg="#1e293b")
        c_row.pack(fill="x", padx=15, pady=8)

        locs = facility_navigation_graph.get_locations()

        tk.Label(c_row, text="Starting Location:", font=("Segoe UI", 9, "bold"), fg="#e2e8f0", bg="#1e293b").pack(side="left", padx=4)
        self.cb_start_loc = ttk.Combobox(c_row, values=locs, font=("Segoe UI", 9), state="readonly", width=22)
        self.cb_start_loc.set("Main Entrance Gate")
        self.cb_start_loc.pack(side="left", padx=6)

        tk.Label(c_row, text="Destination:", font=("Segoe UI", 9, "bold"), fg="#e2e8f0", bg="#1e293b").pack(side="left", padx=(15, 4))
        self.cb_dest_loc = ttk.Combobox(c_row, values=locs, font=("Segoe UI", 9), state="readonly", width=22)
        self.cb_dest_loc.set("Zone D (EV & Priority)")
        self.cb_dest_loc.pack(side="left", padx=6)

        btn_dijkstra = ttk.Button(c_row, text="🚗 Dijkstra Shortest Path", style="Success.TButton",
                                  command=self.gui_run_dijkstra)
        btn_dijkstra.pack(side="left", padx=10)

        btn_bfs = ttk.Button(c_row, text="🌐 BFS Traversal", style="Primary.TButton",
                             command=self.gui_run_bfs)
        btn_bfs.pack(side="left", padx=4)

        btn_dfs = ttk.Button(c_row, text="🌲 DFS Traversal", style="Warning.TButton",
                             command=self.gui_run_dfs)
        btn_dfs.pack(side="left", padx=4)

        # Body: Map Visualizer on Canvas (Left) and Route Output Box (Right)
        body_nav = tk.Frame(container, bg="#0f172a")
        body_nav.pack(fill="both", expand=True)

        # Canvas Map
        canvas_f = tk.LabelFrame(
            body_nav,
            text=" 📐 Facility Layout Network (Adjacency Graph with Meter Distances) ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold")
        )
        canvas_f.pack(side="left", fill="both", expand=True, padx=(0, 6))

        self.nav_canvas = tk.Canvas(canvas_f, bg="#0f172a", highlightthickness=0)
        self.nav_canvas.pack(fill="both", expand=True, padx=8, pady=8)
        self.draw_facility_map()

        # Right Route Details Box
        route_f = tk.LabelFrame(
            body_nav,
            text=" 🧭 Navigation Directions & Distance Breakdown ",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI", 10, "bold"),
            width=420
        )
        route_f.pack(side="right", fill="both", padx=(6, 0))

        self.txt_nav_details = tk.Text(route_f, bg="#0f172a", fg="#38bdf8",
                                       font=("Consolas", 10), width=42, height=18, relief="flat", padx=12, pady=12)
        self.txt_nav_details.pack(fill="both", expand=True, padx=8, pady=8)
        self.txt_nav_details.insert("1.0", "--- PARKING NAVIGATION ENGINE ---\n\nSelect a start and destination above, then click 'Dijkstra Shortest Path' to view optimal driving route with turn-by-turn guidance.")

    def draw_facility_map(self, highlighted_path=None):
        """Draw interactive 2D layout diagram of facility nodes and edges."""
        self.nav_canvas.delete("all")
        W = self.nav_canvas.winfo_width() or 680
        H = self.nav_canvas.winfo_height() or 420

        # Coordinates dictionary for nodes
        coords = {
            "Main Entrance Gate": (70, 70),
            "Security & Ticket Booth": (200, 70),
            "Zone A (Two-Wheelers)": (350, 70),
            "Zone B (Sedans & Compact)": (200, 200),
            "Zone C (SUVs & Vans)": (350, 200),
            "Zone D (EV & Priority)": (500, 200),
            "Elevator & Stairwell Hub": (350, 310),
            "Automated Payment Kiosk": (500, 310),
            "Exit Gate 1 (North)": (620, 110),
            "Exit Gate 2 (South)": (620, 310),
        }

        # Draw edges
        highlight_edges = set()
        if highlighted_path and len(highlighted_path) > 1:
            for i in range(len(highlighted_path) - 1):
                u, v = highlighted_path[i], highlighted_path[i + 1]
                highlight_edges.add((u, v))
                highlight_edges.add((v, u))

        for loc1, loc2, dist in facility_edges:
            if loc1 in coords and loc2 in coords:
                x1, y1 = coords[loc1]
                x2, y2 = coords[loc2]

                is_hl = (loc1, loc2) in highlight_edges
                line_col = "#10b981" if is_hl else "#334155"
                line_w = 4 if is_hl else 2

                self.nav_canvas.create_line(x1, y1, x2, y2, fill=line_col, width=line_w)

                # Distance label at midpoint
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                self.nav_canvas.create_text(mx, my - 6, text=f"{dist}m", fill="#94a3b8", font=("Segoe UI", 8, "bold"))

        # Draw nodes
        for name, (nx, ny) in coords.items():
            meta = facility_navigation_graph.node_meta.get(name, {})
            ntype = meta.get("type", "Zone")

            # Determine color by type
            if ntype == "Entrance":
                fill_c = "#0284c7"
            elif ntype == "Exit":
                fill_c = "#f43f5e"
            elif ntype == "Zone":
                fill_c = "#059669"
            elif ntype == "Kiosk":
                fill_c = "#d97706"
            else:
                fill_c = "#8b5cf6"

            is_in_path = highlighted_path and name in highlighted_path
            border_c = "#f8fafc" if is_in_path else "#0f172a"
            r = 18 if is_in_path else 14

            self.nav_canvas.create_oval(nx - r, ny - r, nx + r, ny + r, fill=fill_c, outline=border_c, width=2)

            # Node label text
            short_name = name.split("(")[0].strip()
            self.nav_canvas.create_text(nx, ny + r + 10, text=short_name, fill="#f8fafc", font=("Segoe UI", 8, "bold"))

    # ==========================================================
    # TAB 8: REPORTS & HISTORY
    # ==========================================================
    def build_reports_tab(self):
        container = tk.Frame(self.tab_reports, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=10, pady=10)

        # Top Bar with Sorting Actions
        top_bar = tk.Frame(container, bg="#1e293b", padx=10, pady=8)
        top_bar.pack(fill="x", pady=(0, 10))

        tk.Label(top_bar, text="Completed Parking Sessions & Revenue Log",
                 font=("Segoe UI", 11, "bold"), fg="#38bdf8", bg="#1e293b").pack(side="left", padx=4)

        btn_sort_dur = ttk.Button(top_bar, text="Insertion Sort: Duration", command=self.gui_sort_history_duration)
        btn_sort_dur.pack(side="right", padx=4)

        btn_sort_plate = ttk.Button(top_bar, text="Insertion Sort: Vehicle Plate", command=self.gui_sort_history_plate)
        btn_sort_plate.pack(side="right", padx=4)

        btn_refresh_rep = ttk.Button(top_bar, text="🔄 Refresh Report", style="Primary.TButton",
                                     command=self.populate_history_tree)
        btn_refresh_rep.pack(side="right", padx=4)

        # Treeview for Completed History
        cols = ("id", "plate", "driver", "type", "slot", "in_time", "out_time", "dur", "fee", "status")
        self.history_tree = ttk.Treeview(container, columns=cols, show="headings", height=14)
        self.history_tree.heading("id", text="ID")
        self.history_tree.heading("plate", text="License Plate")
        self.history_tree.heading("driver", text="Customer")
        self.history_tree.heading("type", text="Category")
        self.history_tree.heading("slot", text="Slot")
        self.history_tree.heading("in_time", text="Entry Time")
        self.history_tree.heading("out_time", text="Exit Time")
        self.history_tree.heading("dur", text="Duration (hrs)")
        self.history_tree.heading("fee", text="Fee (Rs.)")
        self.history_tree.heading("status", text="Payment")

        self.history_tree.column("id", width=55, anchor="center")
        self.history_tree.column("plate", width=120, anchor="center")
        self.history_tree.column("driver", width=120)
        self.history_tree.column("type", width=100, anchor="center")
        self.history_tree.column("slot", width=65, anchor="center")
        self.history_tree.column("in_time", width=135, anchor="center")
        self.history_tree.column("out_time", width=135, anchor="center")
        self.history_tree.column("dur", width=85, anchor="center")
        self.history_tree.column("fee", width=85, anchor="center")
        self.history_tree.column("status", width=80, anchor="center")

        h_scroll = ttk.Scrollbar(container, orient="vertical", command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=h_scroll.set)
        self.history_tree.pack(side="left", fill="both", expand=True)
        h_scroll.pack(side="right", fill="y")

    # ==========================================================
    # GUI DATA BINDING & POPULATION HELPERS
    # ==========================================================
    def refresh_all_views(self):
        """Synchronize all tables, trees, KPIs, and progress indicators."""
        self.update_kpis()
        self.populate_dash_tree()
        self.populate_slots_tree()
        self.populate_exit_tree()
        self.populate_queues_trees()
        self.populate_inorder_tree()
        self.populate_history_tree()
        self.draw_facility_map()

    def update_kpis(self):
        """Update top metric KPI numbers."""
        summary = get_system_summary(
            active_slots, active_linked_list, completed_history,
            waiting_fifo_queue, priority_vehicle_queue
        )
        self.kpi_cards["total_slots"].config(text=str(summary["total_slots"]))
        self.kpi_cards["avail_slots"].config(text=str(summary["available_slots"]))
        self.kpi_cards["occ_slots"].config(text=str(summary["occupied_slots"]))
        self.kpi_cards["waiting_total"].config(text=str(summary["total_waiting"]))
        self.kpi_cards["total_revenue"].config(text=f"Rs. {summary['total_revenue']:.2f}")

        # Update Zone occupancy labels
        for z in ["Zone A", "Zone B", "Zone C", "Zone D"]:
            z_slots = [s for s in active_slots if s.get("zone") == z]
            z_occ = sum(1 for s in z_slots if s.get("is_occupied"))
            z_tot = len(z_slots)
            pct = (z_occ / z_tot * 100) if z_tot > 0 else 0
            if z in self.zone_progress_labels:
                col = "#f43f5e" if pct >= 80 else ("#f59e0b" if pct >= 50 else "#10b981")
                self.zone_progress_labels[z].config(
                    text=f"Occupied: {z_occ}/{z_tot} ({pct:.0f}%)",
                    fg=col
                )

    def populate_dash_tree(self):
        """Fill dashboard parked vehicles list."""
        self.dash_tree.delete(*self.dash_tree.get_children())
        for rec in active_linked_list.get_all_records():
            self.dash_tree.insert("", "end", values=(
                f"#{rec.get('parking_id')}",
                rec.get("vehicle_number"),
                rec.get("slot_id"),
                rec.get("vehicle_type"),
                rec.get("customer_name"),
                rec.get("entry_time")
            ))

    def populate_slots_tree(self, custom_list=None):
        """Fill slots management treeview with filtering."""
        self.slots_tree.delete(*self.slots_tree.get_children())
        items = custom_list if custom_list is not None else active_slots

        zone_f = self.slot_filter_var.get()
        stat_f = self.status_filter_var.get()

        for s in items:
            if zone_f != "All Zones" and s.get("zone") != zone_f:
                continue
            if stat_f == "Available Only" and s.get("is_occupied"):
                continue
            if stat_f == "Occupied Only" and not s.get("is_occupied"):
                continue

            status_str = "OCCUPIED" if s.get("is_occupied") else "AVAILABLE"
            pid_str = f"#{s['current_parking_id']}" if s.get("current_parking_id") else "-"

            self.slots_tree.insert("", "end", values=(
                s.get("slot_id"),
                s.get("zone"),
                s.get("slot_type"),
                f"Rs. {s.get('hourly_rate'):.2f}",
                status_str,
                pid_str
            ))

    def populate_exit_tree(self):
        """Fill active vehicles tree for exit checkout."""
        self.exit_tree.delete(*self.exit_tree.get_children())
        for rec in active_linked_list.get_all_records():
            self.exit_tree.insert("", "end", values=(
                rec.get("parking_id"),
                rec.get("vehicle_number"),
                rec.get("slot_id"),
                rec.get("customer_name"),
                rec.get("entry_time"),
                f"Rs.{rec.get('hourly_rate')}"
            ))

    def populate_queues_trees(self):
        """Fill priority and standard FIFO queue tables."""
        # Priority Queue
        self.pq_tree.delete(*self.pq_tree.get_children())
        for item in priority_vehicle_queue.get_all():
            v = item["vehicle"]
            rank_label = item.get("priority_label", f"Priority {item['priority']}")
            self.pq_tree.insert("", "end", values=(
                rank_label,
                v.get("vehicle_number"),
                v.get("customer_name"),
                v.get("phone", "N/A"),
                v.get("vehicle_type"),
                v.get("wait_since", "N/A")
            ))

        # FIFO Queue
        self.wq_tree.delete(*self.wq_tree.get_children())
        for idx, v in enumerate(waiting_fifo_queue.get_all(), start=1):
            self.wq_tree.insert("", "end", values=(
                f"Position {idx}",
                v.get("vehicle_number"),
                v.get("customer_name"),
                v.get("phone", "N/A"),
                v.get("vehicle_type"),
                v.get("wait_since", "N/A")
            ))

    def populate_inorder_tree(self):
        """Fill BST sorted inorder list."""
        self.inorder_tree.delete(*self.inorder_tree.get_children())
        sorted_records = parking_bst_index.inorder()
        for r in sorted_records:
            if isinstance(r, dict):
                self.inorder_tree.insert("", "end", values=(
                    f"#{r.get('parking_id')}",
                    r.get("vehicle_number"),
                    r.get("slot_id"),
                    r.get("customer_name")
                ))

    def populate_history_tree(self, custom_list=None):
        """Fill completed parking history table."""
        self.history_tree.delete(*self.history_tree.get_children())
        records = custom_list if custom_list is not None else completed_history
        for h in records:
            self.history_tree.insert("", "end", values=(
                f"#{h.get('parking_id')}",
                h.get("vehicle_number"),
                h.get("customer_name"),
                h.get("vehicle_type"),
                h.get("slot_id"),
                h.get("entry_time"),
                h.get("exit_time"),
                f"{h.get('duration_hours'):.2f}",
                f"Rs. {h.get('total_fee'):.2f}",
                h.get("payment_status", "Paid")
            ))

    # ==========================================================
    # ACTION HANDLERS
    # ==========================================================
    def gui_add_slot(self):
        sid = self.entry_slot_id.get().strip()
        zone = self.cb_zone.get().strip()
        stype = self.cb_slot_vtype.get().strip()
        rate_str = self.entry_slot_rate.get().strip()

        slot = add_parking_slot(active_slots, sid, zone, stype, rate_str)
        if slot:
            undo_operation_stack.push({
                "action_type": "ADD_SLOT",
                "slot_id": slot["slot_id"],
                "slot_ref": slot,
                "description": f"Added Slot {slot['slot_id']} to {zone}"
            })
            messagebox.showinfo("Slot Added", f"Parking Slot '{slot['slot_id']}' added successfully!")
            self.entry_slot_id.delete(0, "end")
            self.refresh_all_views()

    def gui_update_slot(self):
        selected = self.slots_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a slot from the table to update.")
            return

        item = self.slots_tree.item(selected[0])
        sid = item["values"][0]
        zone = self.cb_zone.get().strip()
        stype = self.cb_slot_vtype.get().strip()
        rate_str = self.entry_slot_rate.get().strip()

        updated = update_parking_slot(active_slots, sid, zone=zone, slot_type=stype, hourly_rate=rate_str)
        if updated:
            messagebox.showinfo("Slot Updated", f"Slot '{sid}' updated successfully!")
            self.refresh_all_views()

    def gui_delete_slot(self):
        selected = self.slots_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a slot from the table to delete.")
            return

        item = self.slots_tree.item(selected[0])
        sid = item["values"][0]

        if messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete Parking Slot '{sid}'?"):
            ok = delete_parking_slot(active_slots, sid)
            if ok:
                messagebox.showinfo("Slot Deleted", f"Slot '{sid}' was deleted.")
                self.refresh_all_views()

    def gui_sort_slots_by_id(self):
        sorted_s = bubble_sort_slots(active_slots, key="slot_id", ascending=True)
        self.populate_slots_tree(sorted_s)
        messagebox.showinfo("Bubble Sort Complete", "Parking slots sorted alphabetically by Slot ID using Bubble Sort.")

    def gui_sort_slots_by_rate(self):
        sorted_s = bubble_sort_slots(active_slots, key="hourly_rate", ascending=True)
        self.populate_slots_tree(sorted_s)
        messagebox.showinfo("Bubble Sort Complete", "Parking slots sorted by Hourly Rate (Ascending) using Bubble Sort.")

    def gui_park_vehicle(self):
        plate = self.entry_plate.get().strip()
        cname = self.entry_cname.get().strip()
        phone = self.entry_phone.get().strip()
        vtype = self.cb_vtype.get().strip()
        prio_str = self.cb_priority.get()
        prio = 1 if "Priority 1" in prio_str else (2 if "Priority 2" in prio_str else 3)

        if not plate or not cname:
            messagebox.showerror("Missing Information", "Please enter Vehicle License Plate and Driver Name.")
            return

        vdata = {
            "vehicle_number": plate,
            "customer_name": cname,
            "phone": phone,
            "vehicle_type": vtype,
            "priority": prio
        }

        rec, msg = allocate_slot(
            active_slots, vdata, active_linked_list, parking_bst_index,
            completed_history, waiting_fifo_queue, priority_vehicle_queue
        )

        if rec:
            undo_operation_stack.push({
                "action_type": "ALLOCATE_SLOT",
                "parking_id": rec["parking_id"],
                "slot_id": rec["slot_id"],
                "record_ref": rec,
                "description": f"Parked {rec['vehicle_number']} in Slot {rec['slot_id']}"
            })

            # Build formatted ticket text
            ticket_text = (
                "==========================================\n"
                "  SMART PARKING SYSTEM - PARKING TICKET   \n"
                "==========================================\n"
                f" Parking ID     : #{rec['parking_id']}\n"
                f" Vehicle Plate  : {rec['vehicle_number']}\n"
                f" Driver Name    : {rec['customer_name']}\n"
                f" Contact Phone  : {rec['phone']}\n"
                f" Vehicle Type   : {rec['vehicle_type']}\n"
                f" ALLOCATED SLOT : {rec['slot_id']} ({rec['zone']})\n"
                f" Hourly Rate    : Rs. {rec['hourly_rate']:.2f} / hr\n"
                f" Entry Timestamp: {rec['entry_time']}\n"
                "------------------------------------------\n"
                " Please retain this ticket until exiting. \n"
                " Enjoy your visit!\n"
                "=========================================="
            )
            self.txt_ticket.configure(state="normal")
            self.txt_ticket.delete("1.0", "end")
            self.txt_ticket.insert("1.0", ticket_text)
            self.txt_ticket.configure(state="disabled")

            messagebox.showinfo("Parking Pass Issued", f"Vehicle successfully parked in Slot '{rec['slot_id']}' with Parking ID #{rec['parking_id']}!")
            self.entry_plate.delete(0, "end")
            self.entry_cname.delete(0, "end")
            self.entry_phone.delete(0, "end")
            self.refresh_all_views()
        else:
            messagebox.showwarning("Notice", msg)
            self.refresh_all_views()

    def gui_exit_vehicle(self):
        selected = self.exit_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select an active vehicle to exit.")
            return

        item = self.exit_tree.item(selected[0])
        pid = int(item["values"][0])

        bill, msg = release_slot(
            active_slots, pid, active_linked_list, parking_bst_index,
            completed_history, waiting_fifo_queue, priority_vehicle_queue,
            undo_operation_stack
        )

        if bill:
            bill_text = (
                "==========================================\n"
                "     SMART PARKING SYSTEM - EXIT BILL     \n"
                "==========================================\n"
                f" Receipt ID     : #{bill['parking_id']}\n"
                f" Vehicle Plate  : {bill['vehicle_number']}\n"
                f" Customer Name  : {bill['customer_name']}\n"
                f" Slot Released  : {bill['slot_id']} ({bill['zone']})\n"
                f" Vehicle Type   : {bill['vehicle_type']}\n"
                f" Entry Time     : {bill['entry_time']}\n"
                f" Exit Time      : {bill['exit_time']}\n"
                f" Total Duration : {bill['duration_hours']} hours\n"
                f" Hourly Rate    : Rs. {bill['hourly_rate']:.2f}\n"
                "------------------------------------------\n"
                f" TOTAL BILL FEE : Rs. {bill['total_fee']:.2f}\n"
                f" Payment Status : {bill['payment_status']} (Cashless UPI)\n"
                "=========================================="
            )
            self.txt_bill.configure(state="normal")
            self.txt_bill.delete("1.0", "end")
            self.txt_bill.insert("1.0", bill_text)
            self.txt_bill.configure(state="disabled")

            messagebox.showinfo("Checkout Completed", f"Vehicle '{bill['vehicle_number']}' checked out! Total Fee: Rs. {bill['total_fee']:.2f}\n\n{msg}")
            self.refresh_all_views()
        else:
            messagebox.showerror("Error", msg)

    def gui_undo_action(self):
        undone = undo_operation_stack.pop()
        if not undone:
            messagebox.showinfo("Stack Empty", "No recent operations available to undo.")
            return

        act_type = undone.get("action_type")
        pid = undone.get("parking_id")
        slot_id = undone.get("slot_id")

        if act_type == "ALLOCATE_SLOT":
            slot = find_slot_by_id(active_slots, slot_id)
            if slot:
                slot["is_occupied"] = False
                slot["current_parking_id"] = None
            active_linked_list.delete_record(pid)
            parking_bst_index.delete(pid)
            messagebox.showinfo("Undo Successful", f"Undid vehicle entry #{pid}. Slot '{slot_id}' is now available.")

        elif act_type == "VEHICLE_EXIT":
            act_rec = undone.get("active_record")
            comp_rec = undone.get("completed_record")
            slot = find_slot_by_id(active_slots, slot_id)
            if slot and not slot.get("is_occupied"):
                slot["is_occupied"] = True
                slot["current_parking_id"] = pid
                active_linked_list.add_record(act_rec)
                parking_bst_index.insert(pid, act_rec)
                if comp_rec in completed_history:
                    completed_history.remove(comp_rec)
                messagebox.showinfo("Undo Successful", f"Undid exit of vehicle #{pid}. Restored to active parked state in Slot '{slot_id}'.")
            else:
                messagebox.showwarning("Cannot Undo", f"Slot '{slot_id}' is already reoccupied.")

        elif act_type == "ADD_SLOT":
            sref = undone.get("slot_ref")
            if sref in active_slots:
                active_slots.remove(sref)
            messagebox.showinfo("Undo Successful", f"Undid addition of slot '{slot_id}'.")

        self.refresh_all_views()

    def gui_admit_priority(self):
        if priority_vehicle_queue.is_empty():
            messagebox.showinfo("Queue Empty", "No vehicles in the Priority Queue.")
            return

        veh = priority_vehicle_queue.dequeue()
        rec, msg = allocate_slot(
            active_slots, veh, active_linked_list, parking_bst_index,
            completed_history, waiting_fifo_queue, priority_vehicle_queue
        )
        if rec:
            messagebox.showinfo("Priority Admitted", f"Priority vehicle '{veh['vehicle_number']}' parked in Slot '{rec['slot_id']}'!")
        else:
            messagebox.showwarning("Notice", msg)
        self.refresh_all_views()

    def gui_cancel_priority(self):
        selected = self.pq_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Select a vehicle from the Priority Queue to cancel.")
            return

        item = self.pq_tree.item(selected[0])
        plate = item["values"][1]
        rem = priority_vehicle_queue.remove_by_vehicle(plate)
        if rem:
            messagebox.showinfo("Cancelled", f"Priority entry for '{plate}' cancelled.")
            self.refresh_all_views()

    def gui_admit_fifo(self):
        if waiting_fifo_queue.is_empty():
            messagebox.showinfo("Queue Empty", "No vehicles in the Standard Waiting Queue.")
            return

        veh = waiting_fifo_queue.dequeue()
        rec, msg = allocate_slot(
            active_slots, veh, active_linked_list, parking_bst_index,
            completed_history, waiting_fifo_queue, priority_vehicle_queue
        )
        if rec:
            messagebox.showinfo("Vehicle Admitted", f"Waiting vehicle '{veh['vehicle_number']}' parked in Slot '{rec['slot_id']}'!")
        else:
            messagebox.showwarning("Notice", msg)
        self.refresh_all_views()

    def gui_cancel_fifo(self):
        selected = self.wq_tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Select a vehicle from the Waiting Queue to cancel.")
            return

        item = self.wq_tree.item(selected[0])
        plate = item["values"][1]
        rem = waiting_fifo_queue.remove_by_vehicle(plate)
        if rem:
            messagebox.showinfo("Cancelled", f"Waiting queue entry for '{plate}' cancelled.")
            self.refresh_all_views()

    def gui_bst_search(self):
        key_str = self.entry_bst_id.get().strip()
        if not key_str.isdigit():
            messagebox.showerror("Invalid Input", "Please enter an integer Parking ID for BST lookup.")
            return

        target_id = int(key_str)
        node, steps, path = parking_bst_index.search(target_id)

        res_text = (
            "===========================================================\n"
            "   BINARY SEARCH TREE (BST) LOGARITHMIC SEARCH ANALYSIS    \n"
            "===========================================================\n"
            f" Target Search Key (Parking ID) : #{target_id}\n"
            f" Algorithm Complexity           : Best O(1), Average/Worst O(log n)\n"
            f" Total Key Comparisons Taken    : {steps}\n"
            f" Binary Search Tree Path Visited: {' -> '.join(map(str, path))}\n"
            "-----------------------------------------------------------\n"
        )

        if node and node.record:
            rec = node.record
            res_text += (
                f" STATUS : RECORD FOUND IN BST!\n\n"
                f" Vehicle License Plate : {rec.get('vehicle_number')}\n"
                f" Driver / Owner Name   : {rec.get('customer_name')}\n"
                f" Assigned Parking Slot : {rec.get('slot_id')} ({rec.get('zone')})\n"
                f" Vehicle Category      : {rec.get('vehicle_type')}\n"
                f" Contact Phone         : {rec.get('phone')}\n"
                f" Entry Timestamp       : {rec.get('entry_time')}\n"
                f" Hourly Rate           : Rs. {rec.get('hourly_rate'):.2f}\n"
            )
        else:
            res_text += (
                f" STATUS : RECORD #{target_id} NOT FOUND IN BST.\n"
                f" Searched path terminated at a null pointer after {steps} comparisons.\n"
            )

        res_text += "===========================================================\n"
        self.txt_search_res.delete("1.0", "end")
        self.txt_search_res.insert("1.0", res_text)

    def gui_linear_search(self):
        plate = self.entry_linear_plate.get().strip()
        if not plate:
            messagebox.showerror("Input Required", "Please enter a Vehicle License Plate.")
            return

        rec, steps = linear_search_record_by_vehicle(active_linked_list.get_all_records(), plate)

        res_text = (
            "===========================================================\n"
            "             LINEAR SEARCH EXECUTION ANALYSIS              \n"
            "===========================================================\n"
            f" Target Vehicle License Plate : '{plate.upper()}'\n"
            f" Algorithm Complexity         : Best O(1), Average/Worst O(n)\n"
            f" Sequential Comparisons Made  : {steps}\n"
            "-----------------------------------------------------------\n"
        )

        if rec:
            res_text += (
                f" STATUS : VEHICLE RECORD FOUND!\n\n"
                f" Parking ID            : #{rec.get('parking_id')}\n"
                f" License Plate         : {rec.get('vehicle_number')}\n"
                f" Driver / Owner        : {rec.get('customer_name')}\n"
                f" Assigned Slot         : {rec.get('slot_id')} ({rec.get('zone')})\n"
                f" Vehicle Category      : {rec.get('vehicle_type')}\n"
                f" Entry Timestamp       : {rec.get('entry_time')}\n"
            )
        else:
            res_text += (
                f" STATUS : VEHICLE '{plate.upper()}' NOT FOUND.\n"
                f" Checked all {steps} active vehicles sequentially.\n"
            )

        res_text += "===========================================================\n"
        self.txt_search_res.delete("1.0", "end")
        self.txt_search_res.insert("1.0", res_text)

    def gui_bst_inorder(self):
        records = parking_bst_index.inorder()
        self.populate_inorder_tree()
        res_text = (
            "===========================================================\n"
            "     BINARY SEARCH TREE (BST) - INORDER TRAVERSAL          \n"
            "===========================================================\n"
            " Traversal Order: Left Subtree -> Current Root -> Right Subtree\n"
            " Property: Inorder traversal of a BST always yields strictly\n"
            "           sorted keys in ascending order!\n"
            "-----------------------------------------------------------\n"
            " Sorted Parking Records in Tree:\n\n"
        )
        for r in records:
            if isinstance(r, dict):
                res_text += f" [ID #{r.get('parking_id'):<5}] Plate: {r.get('vehicle_number'):<15} Slot: {r.get('slot_id'):<6} Owner: {r.get('customer_name')}\n"
        res_text += "===========================================================\n"
        self.txt_search_res.delete("1.0", "end")
        self.txt_search_res.insert("1.0", res_text)

    def gui_run_dijkstra(self):
        start = self.cb_start_loc.get().strip()
        dest = self.cb_dest_loc.get().strip()

        path, dist = facility_navigation_graph.dijkstra(start, dest)
        if path:
            self.draw_facility_map(highlighted_path=path)

            out_text = (
                "====================================================\n"
                "    DIJKSTRA'S SHORTEST PATH NAVIGATION RESULTS     \n"
                "====================================================\n"
                f" Origin Location  : {start}\n"
                f" Destination Node : {dest}\n"
                f" TOTAL DISTANCE   : {dist} METERS\n"
                "----------------------------------------------------\n"
                " OPTIMAL DRIVING / WALKING WAYPOINTS:\n\n"
            )
            for i, p in enumerate(path, start=1):
                arrow = "🏁 (Destination)" if i == len(path) else "➡️"
                out_text += f" Step {i}: {p}  {arrow}\n"

            out_text += (
                "\n----------------------------------------------------\n"
                " Algorithm: Dijkstra's Single-Source Shortest Path\n"
                " Time Complexity: O(V^2) or O((V + E) log V)\n"
                " Path highlighted in GREEN on the layout map!\n"
                "===================================================="
            )
            self.txt_nav_details.delete("1.0", "end")
            self.txt_nav_details.insert("1.0", out_text)
        else:
            messagebox.showerror("Unreachable", f"No connected route found between '{start}' and '{dest}'.")

    def gui_run_bfs(self):
        start = self.cb_start_loc.get().strip()
        order = facility_navigation_graph.get_bfs_order(start)
        if order:
            self.draw_facility_map(highlighted_path=order)
            out_text = (
                "====================================================\n"
                "     BREADTH-FIRST SEARCH (BFS) TRAVERSAL ORDER     \n"
                "====================================================\n"
                f" Starting Location : {start}\n"
                " Exploration Mode  : Layer-by-layer using FIFO Queue\n"
                " Time Complexity   : O(V + E)\n"
                "----------------------------------------------------\n"
                " BFS VISITATION SEQUENCE:\n\n"
            )
            for idx, loc in enumerate(order, start=1):
                out_text += f" [{idx:02d}] {loc}\n"
            out_text += "===================================================="
            self.txt_nav_details.delete("1.0", "end")
            self.txt_nav_details.insert("1.0", out_text)

    def gui_run_dfs(self):
        start = self.cb_start_loc.get().strip()
        order = facility_navigation_graph.get_dfs_order(start)
        if order:
            self.draw_facility_map(highlighted_path=order)
            out_text = (
                "====================================================\n"
                "      DEPTH-FIRST SEARCH (DFS) TRAVERSAL ORDER      \n"
                "====================================================\n"
                f" Starting Location : {start}\n"
                " Exploration Mode  : Deep Branch Exploration (LIFO/Rec)\n"
                " Time Complexity   : O(V + E)\n"
                "----------------------------------------------------\n"
                " DFS VISITATION SEQUENCE:\n\n"
            )
            for idx, loc in enumerate(order, start=1):
                out_text += f" [{idx:02d}] {loc}\n"
            out_text += "===================================================="
            self.txt_nav_details.delete("1.0", "end")
            self.txt_nav_details.insert("1.0", out_text)

    def gui_sort_history_duration(self):
        sorted_h = insertion_sort_records_by_duration(completed_history, ascending=True)
        self.populate_history_tree(sorted_h)
        messagebox.showinfo("Insertion Sort", "Completed parking sessions sorted by duration (Ascending) using Insertion Sort.")

    def gui_sort_history_plate(self):
        sorted_h = insertion_sort_records_by_vehicle_no(completed_history, ascending=True)
        self.populate_history_tree(sorted_h)
        messagebox.showinfo("Insertion Sort", "Completed parking sessions sorted alphabetically by Vehicle Plate using Insertion Sort.")


def main():
    root = tk.Tk()
    app = SmartParkingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
