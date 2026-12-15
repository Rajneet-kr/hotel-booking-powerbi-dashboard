"""Exploratory Data Analysis (EDA) for the Hotel Booking System dataset."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import pandas as pd

NAVY = "#1B365D"
NAVY_PALETTE = ["#1B365D", "#355C8C", "#5B8DB8", "#8EB4D6"]
ACCENT_ORANGE = "#E66C37"
PANEL_BG = "#F4F7FA"
GRID_COLOR = "#D6E0EB"
TEXT_DARK = "#1F2937"
TEXT_MUTED = "#4A5568"

DATASET_PATH = Path("Hotel_Booking_System_PowerBI_Dataset.xlsx")
CHARTS_DIR = Path("charts")

PRIMARY_KEYS = {
    "Fact_Bookings": "Booking_ID",
    "Dim_Properties": "Property_ID",
    "Dim_RoomTypes": "Room_Type_ID",
    "Dim_Channels": "Channel_ID",
    "Dim_Date": "Date",
}


def configure_matplotlib() -> None:
    """Apply clean corporate navy styling and Windows-safe Rupee font fallbacks."""
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Segoe UI", "Nirmala UI", "Arial", "DejaVu Sans"],
            "axes.edgecolor": GRID_COLOR,
            "axes.linewidth": 0.9,
            "axes.facecolor": "#FFFFFF",
            "figure.facecolor": "#FFFFFF",
            "text.color": TEXT_DARK,
            "axes.labelcolor": TEXT_DARK,
            "xtick.color": TEXT_MUTED,
            "ytick.color": TEXT_MUTED,
        }
    )


def load_datasets(excel_path: Path = DATASET_PATH) -> dict[str, pd.DataFrame]:
    """Load all five relational Star Schema sheets from the Excel workbook."""
    sheets = pd.read_excel(excel_path, sheet_name=None, engine="openpyxl")
    fact = sheets["Fact_Bookings"]
    for col in ["Booking_Date", "CheckIn_Date", "CheckOut_Date", "Status_Update_Date"]:
        fact[col] = pd.to_datetime(fact[col])
    sheets["Dim_Date"]["Date"] = pd.to_datetime(sheets["Dim_Date"]["Date"])
    return sheets


def print_data_profile(sheets: dict[str, pd.DataFrame]) -> None:
    """Print shapes, dtypes, missing values, and duplicate primary-key checks."""
    print("=" * 72)
    print("DATASET OVERVIEW & DATA QUALITY CHECKS")
    print("=" * 72)
    for name, df in sheets.items():
        pk = PRIMARY_KEYS[name]
        dup_count = int(df[pk].duplicated().sum())
        nulls = df.isna().sum()
        non_zero_nulls = nulls[nulls > 0].to_dict()
        print(f"\n[{name}] Shape: {df.shape[0]:,} rows x {df.shape[1]} cols | Duplicate {pk}: {dup_count}")
        print("  Dtypes:")
        for col, dtype in df.dtypes.items():
            print(f"    - {col}: {dtype}")
        if non_zero_nulls:
            print(f"  Missing values: {non_zero_nulls}")
            if name == "Fact_Bookings" and "Guest_Rating" in non_zero_nulls:
                breakdown = df[df["Guest_Rating"].isna()]["Booking_Status"].value_counts().to_dict()
                print(f"    (Guest_Rating nulls by Booking_Status: {breakdown} — expected on canceled/uncompleted stays)")
        else:
            print("  Missing values: None")


def compute_kpis(sheets: dict[str, pd.DataFrame]) -> dict[str, float]:
    """Compute core KPIs matching the Power BI _Measures DAX definitions."""
    fact = sheets["Fact_Bookings"]
    confirmed = fact[fact["Is_Canceled"] == 0]

    total_bookings = int(len(fact))
    confirmed_bookings = int(len(confirmed))
    realized_revenue = float(fact["Realized_Revenue_INR"].sum())
    net_revenue = float(fact["Net_Revenue_INR"].sum())
    cancellation_rate = float((fact["Is_Canceled"] == 1).mean() * 100.0)
    revenue_lost = float(fact["Revenue_Lost_Cancellation_INR"].sum())
    ota_commission = float(fact["OTA_Commission_INR"].sum())
    adr = float(confirmed["Gross_Room_Revenue_INR"].sum() / confirmed["Total_Nights"].sum())
    repeat_guest_rate = float((confirmed["Is_Repeated_Guest"] == 1).mean() * 100.0)
    avg_guest_rating = float(fact["Guest_Rating"].mean())

    kpis = {
        "Total Bookings": total_bookings,
        "Confirmed Bookings": confirmed_bookings,
        "Realized Revenue (INR)": realized_revenue,
        "Net Revenue (INR)": net_revenue,
        "Cancellation Rate %": cancellation_rate,
        "Revenue Lost to Cancellations (INR)": revenue_lost,
        "Total OTA Commission (INR)": ota_commission,
        "ADR (INR)": adr,
        "Repeat Guest Rate %": repeat_guest_rate,
        "Avg Guest Rating": avg_guest_rating,
    }

    print("\n" + "=" * 72)
    print("CORE KPIs (MATCHING POWER BI _MEASURES)")
    print("=" * 72)
    print(f"  Total Bookings                    : {total_bookings:,}")
    print(f"  Confirmed Bookings                : {confirmed_bookings:,}")
    print(f"  Realized Revenue (INR)            : ₹{realized_revenue:,.2f}")
    print(f"  Net Revenue (INR)                 : ₹{net_revenue:,.2f}")
    print(f"  Cancellation Rate %               : {cancellation_rate:.2f}%")
    print(f"  Revenue Lost to Cancellations     : ₹{revenue_lost:,.2f}")
    print(f"  Total OTA Commission              : ₹{ota_commission:,.2f}")
    print(f"  ADR (Average Daily Rate)          : ₹{adr:,.2f}")
    print(f"  Repeat Guest Rate %               : {repeat_guest_rate:.2f}%")
    print(f"  Avg Guest Rating                  : {avg_guest_rating:.2f} / 5.00")
    return kpis


def style_axis(ax: plt.Axes, title: str, xlabel: str = "", ylabel: str = "", grid_axis: str = "y") -> None:
    """Apply consistent navy title, subtle panel background, and clean spines."""
    ax.set_facecolor(PANEL_BG)
    ax.set_title(title, fontsize=13, fontweight="bold", color=NAVY, pad=14, loc="left")
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=10, fontweight="semibold", labelpad=8)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=10, fontweight="semibold", labelpad=8)
    ax.grid(axis=grid_axis, color=GRID_COLOR, linestyle="--", linewidth=0.8, alpha=0.8)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def save_figure(fig: plt.Figure, filename: str) -> Path:
    """Ensure charts directory exists and save figure at 300 DPI."""
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = CHARTS_DIR / filename
    fig.tight_layout()
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved chart -> {out_path}")
    return out_path


def plot_monthly_revenue_trend(sheets: dict[str, pd.DataFrame]) -> Path:
    """Chart 1: Monthly Realized Revenue (Jan–Dec, sorted chronologically)."""
    merged = sheets["Fact_Bookings"].merge(
        sheets["Dim_Date"][["Date", "Month_Num", "Month_Short"]],
        left_on="CheckIn_Date",
        right_on="Date",
        how="left",
    )
    monthly = (
        merged.groupby(["Month_Num", "Month_Short"], as_index=False)["Realized_Revenue_INR"]
        .sum()
        .sort_values("Month_Num")
    )

    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    bars = ax.bar(
        monthly["Month_Short"],
        monthly["Realized_Revenue_INR"] / 1e6,
        color=NAVY,
        width=0.62,
        edgecolor="#122643",
        linewidth=0.6,
    )
    ax.plot(
        monthly["Month_Short"],
        monthly["Realized_Revenue_INR"] / 1e6,
        color=ACCENT_ORANGE,
        marker="o",
        linewidth=2.0,
        markersize=5.5,
        label="Trend",
    )
    for bar in bars:
        h = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + 0.22,
            f"₹{h:.2f}M",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="semibold",
            color=NAVY,
            zorder=5,
            bbox={"boxstyle": "round,pad=0.15", "facecolor": PANEL_BG, "edgecolor": "none", "alpha": 0.85},
        )
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"₹{x:.1f}M"))
    ax.set_ylim(0, monthly["Realized_Revenue_INR"].max() / 1e6 * 1.18)
    style_axis(ax, "Monthly Realized Revenue Trend (Jan–Dec)", xlabel="Month", ylabel="Realized Revenue (₹ Millions)")
    ax.legend(frameon=False, loc="upper left")
    return save_figure(fig, "monthly_revenue_trend.png")


def plot_cancellation_rate_by_platform(sheets: dict[str, pd.DataFrame]) -> Path:
    """Chart 2: Horizontal bar chart of Cancellation Rate % by Booking_Platform."""
    merged = sheets["Fact_Bookings"].merge(
        sheets["Dim_Channels"][["Channel_ID", "Booking_Platform"]],
        on="Channel_ID",
        how="left",
    )
    plat = (
        merged.groupby("Booking_Platform", as_index=False)["Is_Canceled"]
        .mean()
        .assign(Cancel_Pct=lambda d: d["Is_Canceled"] * 100.0)
        .sort_values("Cancel_Pct", ascending=True)
    )
    avg_cancel = float(merged["Is_Canceled"].mean() * 100.0)

    fig, ax = plt.subplots(figsize=(10.0, 5.2))
    colors = [NAVY if val >= avg_cancel else "#5B8DB8" for val in plat["Cancel_Pct"]]
    bars = ax.barh(plat["Booking_Platform"], plat["Cancel_Pct"], color=colors, height=0.6)
    ax.axvline(avg_cancel, color=ACCENT_ORANGE, linestyle="--", linewidth=1.6, label=f"Overall Avg ({avg_cancel:.1f}%)")
    for bar in bars:
        w = bar.get_width()
        ax.text(
            w + 0.5,
            bar.get_y() + bar.get_height() / 2,
            f"{w:.1f}%",
            va="center",
            ha="left",
            fontsize=9,
            fontweight="semibold",
            color=TEXT_DARK,
        )
    ax.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax.set_xlim(0, max(plat["Cancel_Pct"].max() * 1.18, 10))
    style_axis(
        ax,
        "Cancellation Rate % by Booking Platform",
        xlabel="Cancellation Rate (%)",
        ylabel="Booking Platform",
        grid_axis="x",
    )
    ax.legend(frameon=False, loc="lower right")
    return save_figure(fig, "cancellation_rate_by_platform.png")


def plot_revenue_by_room_class(sheets: dict[str, pd.DataFrame]) -> Path:
    """Chart 3: Donut chart of Realized Revenue share by Room_Class."""
    merged = sheets["Fact_Bookings"].merge(
        sheets["Dim_RoomTypes"][["Room_Type_ID", "Room_Class"]],
        on="Room_Type_ID",
        how="left",
    )
    room_rev = (
        merged.groupby("Room_Class", as_index=False)["Realized_Revenue_INR"]
        .sum()
        .sort_values("Realized_Revenue_INR", ascending=False)
    )
    total_rev = room_rev["Realized_Revenue_INR"].sum()

    fig, ax = plt.subplots(figsize=(8.8, 5.4))
    labels = [
        f"{row.Room_Class}\n₹{row.Realized_Revenue_INR / 1e6:.2f}M ({row.Realized_Revenue_INR / total_rev * 100:.1f}%)"
        for row in room_rev.itertuples()
    ]
    wedges, _ = ax.pie(
        room_rev["Realized_Revenue_INR"],
        labels=labels,
        colors=NAVY_PALETTE[: len(room_rev)],
        startangle=90,
        counterclock=False,
        wedgeprops={"width": 0.42, "edgecolor": "#FFFFFF", "linewidth": 2.2},
        textprops={"fontsize": 9.5, "fontweight": "semibold", "color": TEXT_DARK},
        labeldistance=1.14,
    )
    ax.text(
        0,
        0.04,
        f"₹{total_rev / 1e6:.2f}M",
        ha="center",
        va="center",
        fontsize=16,
        fontweight="bold",
        color=NAVY,
    )
    ax.text(0, -0.14, "Total Realized\nRevenue", ha="center", va="center", fontsize=9, color=TEXT_MUTED)
    ax.set_title("Realized Revenue Share by Room Class", fontsize=13, fontweight="bold", color=NAVY, pad=16)
    ax.axis("equal")
    return save_figure(fig, "revenue_by_room_class.png")


def plot_meal_plan_ancillary_revenue(sheets: dict[str, pd.DataFrame]) -> Path:
    """Chart 4: Horizontal bar chart of Meal & Ancillary Revenue by Meal_Plan."""
    meal_rev = (
        sheets["Fact_Bookings"]
        .groupby("Meal_Plan", as_index=False)["Meal_Ancillary_Revenue_INR"]
        .sum()
        .sort_values("Meal_Ancillary_Revenue_INR", ascending=True)
    )

    fig, ax = plt.subplots(figsize=(10.0, 4.8))
    bars = ax.barh(
        meal_rev["Meal_Plan"],
        meal_rev["Meal_Ancillary_Revenue_INR"] / 1e6,
        color=NAVY,
        height=0.56,
    )
    for bar in bars:
        w = bar.get_width()
        ax.text(
            w + 0.08,
            bar.get_y() + bar.get_height() / 2,
            f"₹{w:.2f}M",
            va="center",
            ha="left",
            fontsize=9.5,
            fontweight="semibold",
            color=NAVY,
        )
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"₹{x:.1f}M"))
    ax.set_xlim(0, meal_rev["Meal_Ancillary_Revenue_INR"].max() / 1e6 * 1.18)
    style_axis(
        ax,
        "Meal & Ancillary Revenue by Meal Plan",
        xlabel="Ancillary Revenue (₹ Millions)",
        ylabel="Meal Plan",
        grid_axis="x",
    )
    return save_figure(fig, "meal_plan_ancillary_revenue.png")


def main() -> None:
    """Run full EDA profiling, KPI summary, and 300-DPI chart generation."""
    configure_matplotlib()
    sheets = load_datasets()
    print_data_profile(sheets)
    compute_kpis(sheets)
    print("\n" + "=" * 72)
    print("GENERATING 300-DPI MATPLOTLIB CHARTS")
    print("=" * 72)
    plot_monthly_revenue_trend(sheets)
    plot_cancellation_rate_by_platform(sheets)
    plot_revenue_by_room_class(sheets)
    plot_meal_plan_ancillary_revenue(sheets)
    print("\nEDA complete.")


if __name__ == "__main__":
    main()
