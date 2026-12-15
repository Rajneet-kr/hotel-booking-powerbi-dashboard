# Hotel Booking System — Power BI Analytics Dashboard

An interactive, 3-page Business Intelligence dashboard built in **Microsoft Power BI (PBIP / TMDL / PBIR format)** analyzing **2,500 hotel reservations** across **6 Indian properties** (2025–2026). The dashboard tracks top-line revenue, occupancy, OTA commission costs, cancellation risk, and guest behavior in Indian Rupees (`₹`).

---

## Project Overview

- **Dataset:** `Hotel_Booking_System_PowerBI_Dataset.xlsx` (2,500 booking records, 730 calendar days, 5 relational tables)
- **Data Model:** 5-table **Star Schema** (`Fact_Bookings` connected via `1:*` single-direction relationships to `Dim_Properties`, `Dim_RoomTypes`, `Dim_Channels`, and `Dim_Date`)
- **DAX Engine:** 16 standardized measures housed in a dedicated `_Measures` table (INR `₹` and `%` formatting)
- **Architecture:** Modular Power BI Project (`.pbip`) with TMDL semantic model definitions and PBIR report layouts

---

## Dashboard Pages & Key Metrics

### 1. Executive Overview
- **Headline KPIs:** Realized Revenue (`₹58M`), Net Revenue (`₹52M`), Occupancy (`0.7%`), ADR (`₹9,766` / `₹10K`), RevPAR (`₹66`)
- **Visuals:** Monthly Realized Revenue vs. Occupancy % combo chart (`Jan–Dec`), Net Revenue vs. OTA Commission by Property, Room Class revenue share donut (`Deluxe` leads at `31.9%`), and an expandable City → Property performance matrix.

### 2. Channel & Cancellation Risk
- **Headline KPIs:** Cancellation Rate (`24.0%`), Revenue Lost to Cancellations (`₹16M`), Total OTA Commission (`₹6M`), Avg Lead Time (`35.28 days`)
- **Visuals:** Stacked bar chart of bookings by Platform & Status, Lead Time vs. Cancellation Rate scatter plot by Deposit Type, and Quarterly Net Revenue by Market Segment.

### 3. Guest Behavior
- **Headline KPIs:** Total Guests (`5K`), Repeat Guest Rate (`49.8%`), Avg Guest Rating (`4.3 / 5.0`), Avg Length of Stay (`2.5 nights`)
- **Visuals:** 100% stacked column chart of Weekday vs. Weekend nights by Property Category, Meal & Ancillary Revenue by Meal Plan (`BB` leads at `₹5.5M+`), and a granular booking-level details table.

---

## Key Business Insights

1. **Seasonal Demand Peaks:** Revenue and occupancy surge in **Oct–Feb** and dip during **Jul–Sep**—supporting dynamic peak pricing and Q3 monsoon staycation packages.
2. **OTA Commission Impact:** Online TAs (`MakeMyTrip`, `Booking.com`, `Agoda`) drive top volume but cost **`₹6M`** in commissions; shifting repeat guests (`49.8%`) to the **Direct Website** protects net margin.
3. **Cancellation Risk Drivers:** A **`24.0%`** cancellation rate (`₹16M` lost) clusters around long lead times paired with `No Deposit` policies—justifying partial deposits for bookings made >45 days ahead.
4. **High-Value Product Mix:** `Deluxe` rooms (`31.9%`) and `Bed & Breakfast (BB)` meal plans (`₹5.5M+`) lead revenue contribution, while weekday nights exceed 70% across all property categories.

---

## Python Exploratory Data Analysis (EDA)

A reproducible Python, Pandas, and Matplotlib EDA workflow validates the 5-sheet Star Schema dataset, checks data types, missing values (`Guest_Rating` nulls on canceled/uncompleted stays), and primary-key uniqueness, reconciles all core KPIs with the Power BI `_Measures` table, and exports 300-DPI charts:

- **`hotel_booking_eda.ipynb`** — Interactive Jupyter Notebook with data profiling, KPI reconciliation, and embedded charts.
- **`hotel_booking_eda.py`** — Standalone Python script to run the full EDA pipeline and regenerate all PNG visualizations (`python hotel_booking_eda.py`).
- **`charts/`** — Exported 300-DPI Matplotlib PNG charts (`monthly_revenue_trend.png`, `cancellation_rate_by_platform.png`, `revenue_by_room_class.png`, `meal_plan_ancillary_revenue.png`).

---

## Repository Structure

```text
├── Hotel Booking System.pbip                      # Power BI Project launcher
├── Hotel Booking System.Report/                   # PBIR report pages & visuals
├── Hotel Booking System.SemanticModel/            # TMDL tables, relationships & _Measures
├── Hotel_Booking_System_PowerBI_Dataset.xlsx      # 5-sheet Star Schema dataset
├── Hotel_Booking_System_PowerBI_Presentation.pptx # 15-slide project presentation
├── hotel_booking_eda.ipynb                        # Executed Python EDA Jupyter Notebook
├── hotel_booking_eda.py                           # Standalone Python EDA & chart script
├── charts/                                        # 300-DPI Matplotlib EDA PNG charts
└── .gitignore
```
