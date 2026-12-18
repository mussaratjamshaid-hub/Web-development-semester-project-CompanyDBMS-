"""
analytics.py
------------
Calculates every number and chart shape for the Analytics page (/analytics).

All values are calculated LIVE from the records that app.py passes in
(sales orders, payments, invoices, expenses), so the page changes as soon
as you add, edit or delete a record.

The charts are drawn as plain SVG inside templates/analytics.html.
No JavaScript chart library and no internet connection is needed.
Chart colours come from CSS variables, so they also work in Dark mode.
"""
import math
from collections import defaultdict

MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# ---------------------------------------------------------------------------
# Number formatting (also registered as Jinja2 filters in app.py)
# ---------------------------------------------------------------------------
def short_number(value):
    """1250000 -> '1.3M', 545000 -> '545K', 980 -> '980'."""
    value = float(value or 0)
    if abs(value) >= 1_000_000:
        return f"{value / 1_000_000:.1f}M"
    if abs(value) >= 1_000:
        return f"{value / 1_000:.0f}K"
    return f"{value:,.0f}"


def short_money(value):
    """1250000 -> 'Rs 1.3M'."""
    return f"Rs {short_number(value)}"


# ---------------------------------------------------------------------------
# Chart helpers: they return coordinates, the template draws the SVG
# ---------------------------------------------------------------------------
def nice_max(value):
    """Round the top of the y-axis up to a 'nice' number (4 equal steps)."""
    if value <= 0:
        return 1
    power = 10 ** math.floor(math.log10(value))
    for multiplier in (1, 2, 4, 6, 8, 10):
        if multiplier * power >= value:
            return multiplier * power
    return 10 * power


def line_chart(labels, values, width=560, height=270):
    """Points, line path, area path and grid lines for the monthly revenue chart."""
    left, right, top, bottom = 48, 16, 26, 28
    plot_w, plot_h = width - left - right, height - top - bottom
    y_max = nice_max(max(values) if values else 0)
    base_y = top + plot_h

    count = len(values)
    step = plot_w / (count - 1) if count > 1 else 0
    points = []
    for i, (label, value) in enumerate(zip(labels, values)):
        x = left + i * step if count > 1 else left + plot_w / 2
        y = base_y - (value / y_max) * plot_h
        points.append({"x": round(x, 1), "y": round(y, 1), "label": label, "value": value})

    line = " ".join(("M" if i == 0 else "L") + f"{p['x']},{p['y']}" for i, p in enumerate(points))
    area = f"{line} L{points[-1]['x']},{base_y} L{points[0]['x']},{base_y} Z" if points else ""
    grid = [{"y": round(base_y - plot_h * i / 4, 1), "label": short_number(y_max * i / 4)} for i in range(5)]
    peak = max(points, key=lambda p: p["value"]) if points else None

    return {"width": width, "height": height, "left": left, "right": width - right,
            "base_y": base_y, "points": points, "line": line, "area": area, "grid": grid, "peak": peak}


def sparkline(values, width=72, height=28):
    """'x,y x,y ...' text for a small trend line inside a KPI card."""
    if not values:
        return ""
    low, high = min(values), max(values)
    spread = (high - low) or 1
    step = width / (len(values) - 1) if len(values) > 1 else 0
    coords = []
    for i, value in enumerate(values):
        y = height / 2 if high == low else height - 2 - (value - low) / spread * (height - 4)
        coords.append(f"{i * step:.1f},{y:.1f}")
    return " ".join(coords)


def donut(items, radius=54):
    """
    Segments for a donut chart. items = [(label, value), ...]
    Each segment is a circle with a dash pattern (stroke-dasharray) that is shifted
    (stroke-dashoffset) so the segments sit next to each other.
    """
    circumference = 2 * math.pi * radius
    total = sum(value for _, value in items)
    segments, used = [], 0.0
    for index, (label, value) in enumerate(items):
        share = value / total if total else 0
        length = share * circumference
        segments.append({"label": label, "value": value, "pct": share * 100,
                         "dash": f"{length:.2f} {circumference - length:.2f}",
                         "offset": f"{-used:.2f}", "color": index % 6 + 1})
        used += length
    return {"radius": radius, "total": total, "segments": segments}


def bar_rows(totals):
    """{label: value} -> rows sorted from highest to lowest with a width % for the bar."""
    rows = sorted(totals.items(), key=lambda pair: pair[1], reverse=True)
    top = rows[0][1] if rows and rows[0][1] else 1
    return [{"label": label, "value": value, "pct": value / top * 100} for label, value in rows]


# ---------------------------------------------------------------------------
# Main function used by the /analytics route
# ---------------------------------------------------------------------------
def build_analytics(orders, payments, invoices, expenses):
    """
    orders   -> active SalesOrder records
    payments -> active Payment records
    invoices -> active Invoice records
    expenses -> active Expense records
    Returns one dictionary with everything the template needs.
    """
    if not orders:
        return None

    # Look at the most recent year that has orders, from its first month to its last month
    year = max(order.order_date.year for order in orders)
    orders = [order for order in orders if order.order_date.year == year]
    first_month = min(order.order_date.month for order in orders)
    last_month = max(order.order_date.month for order in orders)
    months = list(range(first_month, last_month + 1))
    labels = [MONTH_NAMES[m - 1] for m in months]

    valid_orders = [order for order in orders if order.status != "Cancelled"]

    # ---- monthly totals ----
    revenue_by_month, orders_by_month = defaultdict(float), defaultdict(int)
    for order in valid_orders:
        revenue_by_month[order.order_date.month] += order.total_amount
        orders_by_month[order.order_date.month] += 1

    payments_by_month, expenses_by_month = defaultdict(float), defaultdict(float)
    for payment in payments:
        if payment.payment_date.year == year:
            payments_by_month[payment.payment_date.month] += payment.amount
    year_expenses = [e for e in expenses if e.expense_date.year == year]
    for expense in year_expenses:
        expenses_by_month[expense.expense_date.month] += expense.amount

    monthly_revenue = [revenue_by_month[m] for m in months]
    monthly_orders = [orders_by_month[m] for m in months]
    monthly_avg = [revenue_by_month[m] / orders_by_month[m] if orders_by_month[m] else 0 for m in months]

    # ---- KPI cards ----
    total_revenue = sum(monthly_revenue)
    order_count = len(valid_orders)
    total_received = sum(p.amount for p in payments)
    total_invoiced = sum(i.amount for i in invoices)
    total_expenses = sum(e.amount for e in year_expenses)

    kpis = [
        {"label": "Total revenue", "value": short_money(total_revenue),
         "note": f"{labels[0]} - {labels[-1]} {year}", "spark": sparkline(monthly_revenue)},
        {"label": "Orders", "value": f"{order_count}",
         "note": f"avg {order_count / len(months):.0f} per month", "spark": sparkline(monthly_orders)},
        {"label": "Avg order value", "value": short_money(total_revenue / order_count if order_count else 0),
         "note": "revenue per order", "spark": sparkline(monthly_avg)},
        {"label": "Collection rate",
         "value": f"{(total_received / total_invoiced * 100) if total_invoiced else 0:.1f}%",
         "note": f"{short_money(total_received)} received",
         "spark": sparkline([payments_by_month[m] for m in months])},
        {"label": "Expenses", "value": short_money(total_expenses),
         "note": "all departments", "spark": sparkline([expenses_by_month[m] for m in months])},
    ]

    # ---- products, categories and cities (from the order items) ----
    product_units, product_revenue = defaultdict(int), defaultdict(float)
    category_revenue, city_revenue = defaultdict(float), defaultdict(float)
    for order in valid_orders:
        city_revenue[order.client.city or "Unknown"] += order.total_amount
        for item in order.sales_order_items:
            if item.is_deleted:
                continue
            amount = item.quantity * item.unit_price
            product_units[item.product.name] += item.quantity
            product_revenue[item.product.name] += amount
            category_revenue[item.product.category.name] += amount

    all_products_revenue = sum(product_revenue.values()) or 1
    top_products = [{"name": row["label"], "units": product_units[row["label"]], "revenue": row["value"],
                     "share": row["value"] / all_products_revenue * 100}
                    for row in bar_rows(product_revenue)[:5]]

    cities = bar_rows(city_revenue)[:5]

    # ---- highlight cards ----
    best_index = monthly_revenue.index(max(monthly_revenue))
    highlights = []
    if top_products:
        best = top_products[0]
        highlights.append({"label": "Top product", "value": best["name"],
                           "note": f"{best['units']} units sold, {best['share']:.1f}% of product revenue."})
    if cities:
        highlights.append({"label": "Top city", "value": cities[0]["label"],
                           "note": f"{short_money(cities[0]['value'])} "
                                   f"({cities[0]['value'] / total_revenue * 100:.1f}% of revenue)."})
    highlights.append({"label": "Best month", "value": labels[best_index],
                       "note": f"{short_money(monthly_revenue[best_index])} revenue from "
                               f"{monthly_orders[best_index]} orders."})

    # ---- payments by method / invoices by status ----
    method_totals = defaultdict(float)
    for payment in payments:
        method_totals[payment.method] += payment.amount
    status_totals = defaultdict(float)
    for invoice in invoices:
        status_totals[invoice.status] += invoice.amount

    department_totals = defaultdict(float)
    for expense in year_expenses:
        department_totals[expense.department.name] += expense.amount

    return {
        "year": year,
        "period": f"{labels[0]} - {labels[-1]} {year}",
        "order_count": order_count,
        "kpis": kpis,
        "revenue_chart": line_chart(labels, monthly_revenue),
        "payment_donut": donut([(row["label"], row["value"]) for row in bar_rows(method_totals)]),
        "categories": bar_rows(category_revenue),
        "cities": cities,
        "top_products": top_products,
        "highlights": highlights,
        "departments": bar_rows(department_totals),
        "invoice_donut": donut([(row["label"], row["value"]) for row in bar_rows(status_totals)]),
    }
