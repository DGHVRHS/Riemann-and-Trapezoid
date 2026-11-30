import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Calculus Lab: Riemann Sums & Trapezoidal Rule", layout="wide")

# ==============================================================================
# WORKSHEET PROBLEM DEFINITIONS (PROBLEMS 2 - 13 + BONUS PROBLEM 1)
# ==============================================================================
def f_prob1(x):
    # Bonus Problem 1: Symmetric arch on [0, 10] matching grid points (0,1), (2,5), (5,6.5), (8,5), (10,1)
    x = np.asarray(x, dtype=float)
    return 6.5 - 0.16 * (x - 5.0) ** 2 - 0.0024 * (x - 5.0) ** 4

def f_prob2(x):
    # Problem 2: Decreasing concave-down curve on [0, 12] matching (0,9), (4,8.3), (6,7.1), (8,5.7), (10,3.9), (12,1)
    x = np.asarray(x, dtype=float)
    return 9.0 - 0.032 * (x ** 2) - 0.00197 * (x ** 3)

def f_prob13(t):
    # Problem 13: Braking car velocity on [0, 6] matching (0,55), (1,33), (2,20), (3,12), (4,6.5), (5,2.5), (6,0)
    t = np.asarray(t, dtype=float)
    return 59.8 * np.exp(-0.465 * t) - 4.8


PROBLEMS = {
    "Problem 2: Decreasing Curve on [0, 12] (Graph)": {
        "type": "function",
        "func": f_prob2,
        "a": 0.0,
        "b": 12.0,
        "default_n": 6,
        "x_label": "x",
        "y_label": "y = f(x)",
        "units": "square units",
        "prompt": (
            "**Worksheet Problem 2:**\n"
            "- **(a)** Use $n = 6$ rectangles to estimate the area under $y = f(x)$ from $x = 0$ to $x = 12$ using "
            "**Left Endpoints ($L_6$)**, **Right Endpoints ($R_6$)**, and **Midpoints ($M_6$)** (or try any $n$ and Trapezoids!).\n"
            "- **(b)** Is $L_6$ an underestimate or overestimate of the true area?\n"
            "- **(c)** Is $R_6$ an underestimate or overestimate of the true area?\n"
            "- **(d)** Which of $L_6$, $R_6$, or $M_6$ gives the best estimate? Explain."
        ),
        "guided_notes": (
            "- **Check with $n = 6$:** Notice $\\Delta x = \\frac{12 - 0}{6} = 2$.\n"
            "- Because $f(x)$ is **decreasing** on $[0, 12]$, every left endpoint is higher than the curve across its subinterval, making **$L_6$ an overestimate** and **$R_6$ an underestimate**.\n"
            "- **$M_6$ (Midpoint Rule)** and **$T_6$ (Trapezoidal Rule)** balance out the over- and under-estimation on each subinterval, giving a much closer approximation to the true area (~71.9 square units)."
        )
    },
    "Problem 9: Runner's Speed Table (t = 0 to 3.0 s)": {
        "type": "table",
        "t": [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
        "y": [0.0, 6.2, 10.8, 14.9, 18.1, 19.4, 20.2],
        "x_label": "Time t (s)",
        "y_label": "Speed v (ft/s)",
        "units": "feet (ft)",
        "prompt": (
            "**Worksheet Problem 9:** The speed of a runner increased steadily during the first 3 seconds of a race. "
            "Her speed at $0.5$-second intervals is given in the table. Find **lower** and **upper** estimates for the "
            "distance that she traveled during these three seconds."
        ),
        "guided_notes": (
            "- Here $n = 6$ equal subintervals of width $\\Delta t = 0.5\\text{ s}$.\n"
            "- Because her speed is **strictly increasing**, the **Left Endpoint sum ($L_6 = 39.70\\text{ ft}$)** gives the **lower estimate**, "
            "and the **Right Endpoint sum ($R_6 = 49.80\\text{ ft}$)** gives the **upper estimate**.\n"
            "- Selecting **Trapezoidal Method ($T_6$)** averages the two to give **$44.75\\text{ ft}$**."
        )
    },
    "Problem 10: Motorcycle Speedometer Readings (t = 0 to 60 s)": {
        "type": "table",
        "t": [0.0, 12.0, 24.0, 36.0, 48.0, 60.0],
        "y": [30.0, 28.0, 25.0, 22.0, 24.0, 27.0],
        "x_label": "Time t (s)",
        "y_label": "Velocity v (ft/s)",
        "units": "feet (ft)",
        "prompt": (
            "**Worksheet Problem 10:** Speedometer readings for a motorcycle at $12$-second intervals are given in the table.\n"
            "- **(a)** Estimate the distance traveled using velocities at the **beginning** of the time intervals (Left Endpoints).\n"
            "- **(b)** Give another estimate using velocities at the **end** of the time periods (Right Endpoints).\n"
            "- **(c)** Are your estimates in parts (a) and (b) upper and lower estimates? Explain."
        ),
        "guided_notes": (
            "- With $n = 5$ subintervals of $\\Delta t = 12\\text{ s}$:\n"
            "  - **(a) Left Endpoints ($L_5$):** $12(30 + 28 + 25 + 22 + 24) = \\mathbf{1,548\\text{ ft}}$.\n"
            "  - **(b) Right Endpoints ($R_5$):** $12(28 + 25 + 22 + 24 + 27) = \\mathbf{1,512\\text{ ft}}$.\n"
            "- **(c) Neither is guaranteed to be an upper or lower bound** because velocity is **not monotonic**—it decreases from $t = 0$ to $t = 36\\text{ s}$ and then increases from $t = 36$ to $t = 60\\text{ s}$."
        )
    },
    "Problem 11: Leaking Oil Tank Rate (t = 0 to 10 h)": {
        "type": "table",
        "t": [0.0, 2.0, 4.0, 6.0, 8.0, 10.0],
        "y": [8.7, 7.6, 6.8, 6.2, 5.7, 5.3],
        "x_label": "Time t (hours)",
        "y_label": "Leak Rate r(t) (L/h)",
        "units": "liters (L)",
        "prompt": (
            "**Worksheet Problem 11:** Oil leaked from a tank at a rate of $r(t)$ liters per hour. The rate decreased "
            "as time passed and values at two-hour intervals are shown. Find **lower** and **upper** estimates for the "
            "total amount of oil that leaked out."
        ),
        "guided_notes": (
            "- With $n = 5$ subintervals of width $\\Delta t = 2\\text{ hours}$:\n"
            "- Because $r(t)$ is **strictly decreasing**, the **Right Endpoint sum ($R_5 = 63.2\\text{ L}$)** gives the **lower estimate**, "
            "and the **Left Endpoint sum ($L_5 = 70.0\\text{ L}$)** gives the **upper estimate**.\n"
            "- The **Trapezoidal Rule ($T_5$)** gives **$66.6\\text{ L}$**."
        )
    },
    "Problem 12: Space Shuttle Endeavour Liftoff (Unequal Intervals, t = 0 to 62 s)": {
        "type": "table",
        "t": [0.0, 10.0, 15.0, 20.0, 32.0, 59.0, 62.0],
        "y": [0.0, 185.0, 319.0, 447.0, 742.0, 1325.0, 1445.0],
        "x_label": "Time t (s)",
        "y_label": "Velocity v (ft/s)",
        "units": "feet (ft)",
        "prompt": (
            "**Worksheet Problem 12:** NASA velocity data for Space Shuttle *Endeavour* (STS-49) uses **unequally spaced** "
            "time intervals $\\Delta t_i = t_i - t_{i-1}$. Estimate the height above Earth's surface **$62\\text{ seconds}$ after liftoff** "
            "(note that the $t = 125\\text{ s}$ SRB separation row occurs after $t = 62\\text{ s}$)."
        ),
        "guided_notes": (
            "- Notice the $6$ unequal time intervals up to $t = 62\\text{ s}$ have widths $\\Delta t_i = 10, 5, 5, 12, 27, 3\\text{ seconds}$.\n"
            "- **Left Endpoints ($L_6$ — Lower Estimate):** $10(0) + 5(185) + 5(319) + 12(447) + 27(742) + 3(1325) = \\mathbf{31,893\\text{ ft}}$.\n"
            "- **Right Endpoints ($R_6$ — Upper Estimate):** $10(185) + 5(319) + 5(447) + 12(742) + 27(1325) + 3(1445) = \\mathbf{54,694\\text{ ft}}$.\n"
            "- **Trapezoidal Estimate ($T_6$):** $\\mathbf{43,293.5\\text{ ft}}$ (closest to actual altitude ~43,000 ft!)."
        )
    },
    "Problem 13: Braking Car Velocity Graph (t = 0 to 6 s)": {
        "type": "function",
        "func": f_prob13,
        "a": 0.0,
        "b": 6.0,
        "default_n": 6,
        "x_label": "Time t (seconds)",
        "y_label": "Velocity v (ft/s)",
        "units": "feet (ft)",
        "prompt": (
            "**Worksheet Problem 13:** The velocity graph of a braking car is shown from $t = 0$ to $t = 6$ seconds. "
            "Use rectangles (or trapezoids) to estimate the distance traveled by the car while the brakes are applied."
        ),
        "guided_notes": (
            "- Try $n = 6$ subintervals ($\\Delta t = 1\\text{ s}$) and compare **Left ($L_6$)**, **Right ($R_6$)**, **Midpoint ($M_6$)**, and **Trapezoids ($T_6$)**.\n"
            "- Because the car's velocity is **decreasing and concave up**, $L_6$ (~127.0 ft) is an **overestimate**, $R_6$ (~72.0 ft) is an **underestimate**, "
            "and **$M_6$ (~96.9 ft)** or **$T_6$ (~99.5 ft)** closely approximates the true stopping distance (~97.8 ft)."
        )
    },
    "Bonus Problem 1: Symmetric Arch on [0, 10] (Graph)": {
        "type": "function",
        "func": f_prob1,
        "a": 0.0,
        "b": 10.0,
        "default_n": 5,
        "x_label": "x",
        "y_label": "y = f(x)",
        "units": "square units",
        "prompt": (
            "**Worksheet Problem 1 (Warm-Up):**\n"
            "- **(a)** Use $n = 5$ rectangles to find estimates for the area under $f(x)$ from $x = 0$ to $x = 10$.\n"
            "- **(b)** Increase the slider to $n = 10$ rectangles (and higher!) to see how the approximation improves."
        ),
        "guided_notes": (
            "- Because $f(x)$ is symmetric on $[0, 10]$ (increasing on $[0, 5]$ and decreasing on $[5, 10]$), "
            "$L_n$ and $R_n$ give the exact same value, while **$M_n$** and **$T_n$** converge rapidly to the true area (~47.3 square units)."
        )
    }
}


# ==============================================================================
# COMPUTATION & VISUALIZATION HELPERS
# ==============================================================================
def compute_function_riemann(func, a, b, n, method):
    edges = np.linspace(a, b, n + 1)
    dx = (b - a) / n
    lefts = edges[:-1]
    rights = edges[1:]
    mids = 0.5 * (lefts + rights)

    if method == "Left Endpoints":
        sample_x = lefts
        heights = func(lefts)
        areas = heights * dx
    elif method == "Right Endpoints":
        sample_x = rights
        heights = func(rights)
        areas = heights * dx
    elif method == "Midpoints":
        sample_x = mids
        heights = func(mids)
        areas = heights * dx
    else:  # Trapezoid Method
        y_l = func(lefts)
        y_r = func(rights)
        sample_x = mids
        heights = 0.5 * (y_l + y_r)
        areas = heights * dx

    total_area = float(np.sum(areas))

    # Build polygon records for Vega-Lite rendering
    poly_records = []
    for i in range(n):
        x0, x1 = float(lefts[i]), float(rights[i])
        if method == "Trapezoid Method":
            y0, y1 = float(func(x0)), float(func(x1))
        else:
            y0 = y1 = float(heights[i])
        corners = [(x0, 0.0), (x0, y0), (x1, y1), (x1, 0.0)]
        for order_idx, (px, py) in enumerate(corners):
            poly_records.append({
                "shape_id": f"Subinterval {i + 1}",
                "order": order_idx,
                "x": px,
                "y": py,
                "area": round(float(areas[i]), 4)
            })

    # Sample points markers
    if method == "Trapezoid Method":
        pts_x = edges
        pts_y = func(edges)
    else:
        pts_x = sample_x
        pts_y = heights
    sample_records = [{"x": float(sx), "y": float(sy)} for sx, sy in zip(pts_x, pts_y)]

    # Step-by-step breakdown dataframe
    breakdown_rows = []
    for i in range(n):
        row = {
            "Subinterval": f"[{lefts[i]:.3g}, {rights[i]:.3g}]",
            "Width (Δx)": round(float(dx), 4),
        }
        if method == "Trapezoid Method":
            row["f(left)"] = round(float(func(lefts[i])), 4)
            row["f(right)"] = round(float(func(rights[i])), 4)
            row["Avg Height"] = round(float(heights[i]), 4)
        else:
            row["Sample Point (x*)"] = round(float(sample_x[i]), 4)
            row["Height f(x*)"] = round(float(heights[i]), 4)
        row["Area"] = round(float(areas[i]), 4)
        breakdown_rows.append(row)

    # Fine numerical integral for comparison
    fine_x = np.linspace(a, b, 2001)
    true_area = float(np.trapezoid(func(fine_x), fine_x)) if hasattr(np, "trapezoid") else float(np.trapz(func(fine_x), fine_x))

    return total_area, true_area, poly_records, sample_records, pd.DataFrame(breakdown_rows)


def compute_table_riemann(t_vals, y_vals, method):
    t_arr = np.asarray(t_vals, dtype=float)
    y_arr = np.asarray(y_vals, dtype=float)
    n = len(t_arr) - 1
    lefts = t_arr[:-1]
    rights = t_arr[1:]
    dts = rights - lefts
    y_l = y_arr[:-1]
    y_r = y_arr[1:]

    if method == "Left Endpoints":
        heights = y_l
        sample_x = lefts
    elif method == "Right Endpoints":
        heights = y_r
        sample_x = rights
    elif method == "Trapezoid Method":
        heights = 0.5 * (y_l + y_r)
        sample_x = 0.5 * (lefts + rights)
    else:  # Midpoints using every other point when n is even
        if n % 2 == 0:
            lefts = t_arr[0::2][:-1]
            rights = t_arr[2::2]
            dts = rights - lefts
            sample_x = t_arr[1::2]
            heights = y_arr[1::2]
            n = len(lefts)
        else:
            heights = 0.5 * (y_l + y_r)
            sample_x = 0.5 * (lefts + rights)

    areas = heights * dts
    total_area = float(np.sum(areas))

    poly_records = []
    for i in range(n):
        x0, x1 = float(lefts[i]), float(rights[i])
        if method == "Trapezoid Method":
            y0, y1 = float(y_l[i]), float(y_r[i])
        else:
            y0 = y1 = float(heights[i])
        for order_idx, (px, py) in enumerate([(x0, 0.0), (x0, y0), (x1, y1), (x1, 0.0)]):
            poly_records.append({
                "shape_id": f"Interval {i + 1}",
                "order": order_idx,
                "x": px,
                "y": py,
                "area": round(float(areas[i]), 4)
            })

    sample_records = [{"x": float(sx), "y": float(sy)} for sx, sy in zip(sample_x, heights)]

    breakdown_rows = []
    for i in range(n):
        row = {
            "Interval": f"[{lefts[i]:g}, {rights[i]:g}]",
            "Width (Δt)": round(float(dts[i]), 4),
        }
        if method == "Trapezoid Method":
            row["Left Value"] = round(float(y_l[i]), 4)
            row["Right Value"] = round(float(y_r[i]), 4)
            row["Avg Height"] = round(float(heights[i]), 4)
        else:
            row["Sample Time (t*)"] = round(float(sample_x[i]), 4)
            row["Height"] = round(float(heights[i]), 4)
        row["Subinterval Estimate"] = round(float(areas[i]), 4)
        breakdown_rows.append(row)

    return total_area, poly_records, sample_records, pd.DataFrame(breakdown_rows)


def render_riemann_visual(curve_records, poly_records, sample_records, x_title, y_title, title, is_table=False):
    layers = [
        {
            "data": {"values": poly_records},
            "mark": {
                "type": "line",
                "filled": True,
                "fillOpacity": 0.32,
                "color": "#3b82f6",
                "stroke": "#1d4ed8",
                "strokeWidth": 1.6
            },
            "encoding": {
                "x": {"field": "x", "type": "quantitative", "title": x_title},
                "y": {"field": "y", "type": "quantitative", "title": y_title},
                "detail": {"field": "shape_id", "type": "nominal"},
                "order": {"field": "order", "type": "quantitative"},
                "tooltip": [
                    {"field": "shape_id", "type": "nominal", "title": "Region"},
                    {"field": "area", "type": "quantitative", "title": "Captured Area"}
                ]
            }
        },
        {
            "data": {"values": curve_records},
            "mark": {
                "type": "line",
                "color": "#dc2626",
                "strokeWidth": 3,
                "point": is_table
            },
            "encoding": {
                "x": {"field": "x", "type": "quantitative"},
                "y": {"field": "y", "type": "quantitative"}
            }
        },
        {
            "data": {"values": sample_records},
            "mark": {"type": "circle", "size": 85, "color": "#111827"},
            "encoding": {
                "x": {"field": "x", "type": "quantitative"},
                "y": {"field": "y", "type": "quantitative"},
                "tooltip": [
                    {"field": "x", "type": "quantitative", "title": x_title},
                    {"field": "y", "type": "quantitative", "title": y_title}
                ]
            }
        }
    ]
    spec = {
        "title": title,
        "height": 430,
        "layer": layers
    }
    st.vega_lite_chart(spec, use_container_width=True)


# ==============================================================================
# MAIN INTERFACE
# ==============================================================================
st.title("📐 Calculus Interactive Lab: Riemann Sums & Trapezoidal Rule")
st.markdown(
    "Select any problem from your **Riemann Sums Worksheet (Problems 2–13)** below. Build custom rectangles or trapezoids "
    "using **Left Endpoints**, **Right Endpoints**, **Midpoints**, or the **Trapezoid Method**, visualize the captured area "
    "under the curve, and inspect the exact step-by-step calculation."
)

# Sidebar Controls
with st.sidebar:
    st.header("🎛️ Riemann Sum Builder")
    selected_prob_name = st.selectbox("1. Choose Worksheet Problem:", list(PROBLEMS.keys()))
    prob = PROBLEMS[selected_prob_name]

    if prob["type"] == "function":
        method = st.radio(
            "2. Approximation Method:",
            ["Left Endpoints", "Right Endpoints", "Midpoints", "Trapezoid Method"],
            index=0
        )
        n_rects = st.slider(
            "3. Number of Rectangles / Trapezoids (n):",
            min_value=1,
            max_value=50,
            value=prob["default_n"],
            step=1
        )
        quick_c1, quick_c2 = st.columns(2)
        st.caption(f"Interval: $[{prob['a']:g}, {prob['b']:g}]$ | Width $\\Delta x = {(prob['b'] - prob['a']) / n_rects:.4f}$")
    else:
        n_intervals = len(prob["t"]) - 1
        avail_methods = ["Left Endpoints", "Right Endpoints", "Trapezoid Method"]
        if n_intervals % 2 == 0 and len(set(np.diff(prob["t"]))) == 1:
            avail_methods.insert(2, "Midpoints")
        method = st.radio("2. Approximation Method:", avail_methods, index=0)
        st.info(f"Table problem uses the **{n_intervals} recorded time intervals** from the worksheet.")

    st.divider()
    st.subheader("📘 Formula Quick-Guide")
    st.markdown(
        "- **Left ($L_n$):** $\\sum_{i=1}^n f(x_{i-1})\\Delta x_i$\n"
        "- **Right ($R_n$):** $\\sum_{i=1}^n f(x_i)\\Delta x_i$\n"
        "- **Midpoint ($M_n$):** $\\sum_{i=1}^n f\\!\\left(\\frac{x_{i-1}+x_i}{2}\\right)\\Delta x_i$\n"
        "- **Trapezoid ($T_n$):** $\\sum_{i=1}^n \\frac{f(x_{i-1}) + f(x_i)}{2}\\Delta x_i$"
    )

# Problem Prompt Banner
st.info(prob["prompt"])

# Compute & Render Active Problem
if prob["type"] == "function":
    est_area, true_area, poly_recs, samp_recs, df_steps = compute_function_riemann(
        prob["func"], prob["a"], prob["b"], n_rects, method
    )

    # Compare all 4 methods at the chosen n
    l_val, _, _, _, _ = compute_function_riemann(prob["func"], prob["a"], prob["b"], n_rects, "Left Endpoints")
    r_val, _, _, _, _ = compute_function_riemann(prob["func"], prob["a"], prob["b"], n_rects, "Right Endpoints")
    m_val, _, _, _, _ = compute_function_riemann(prob["func"], prob["a"], prob["b"], n_rects, "Midpoints")
    t_val, _, _, _, _ = compute_function_riemann(prob["func"], prob["a"], prob["b"], n_rects, "Trapezoid Method")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric(f"Selected ({method}, n={n_rects})", f"{est_area:.4f}")
    m2.metric("True Area (Exact Integral)", f"{true_area:.4f}")
    diff = est_area - true_area
    m3.metric("Approximation Error", f"{diff:+.4f}", delta=f"{'Overestimate' if diff > 0.0005 else ('Underestimate' if diff < -0.0005 else 'Exact')}", delta_color="off")
    m4.metric("Subinterval Width (Δx)", f"{(prob['b'] - prob['a']) / n_rects:.4f}")

    # Summary strip for all 4 methods at current n
    with st.container(border=True):
        c1, c2, c3, c4 = st.columns(4)
        c1.write(f"**$L_{{{n_rects}}}$ (Left):** `{l_val:.4f}`")
        c2.write(f"**$R_{{{n_rects}}}$ (Right):** `{r_val:.4f}`")
        c3.write(f"**$M_{{{n_rects}}}$ (Midpoint):** `{m_val:.4f}`")
        c4.write(f"**$T_{{{n_rects}}}$ (Trapezoid):** `{t_val:.4f}`")

    left_col, right_col = st.columns([1.45, 1])
    with left_col:
        xs_fine = np.linspace(prob["a"], prob["b"], 250)
        ys_fine = prob["func"](xs_fine)
        curve_recs = [{"x": float(cx), "y": float(cy)} for cx, cy in zip(xs_fine, ys_fine)]
        render_riemann_visual(
            curve_recs, poly_recs, samp_recs,
            prob["x_label"], prob["y_label"],
            f"{selected_prob_name} — {method} with n = {n_rects} ({est_area:.4f} {prob['units']})",
            is_table=False
        )

    with right_col:
        st.subheader("🧮 Subinterval Breakdown")
        st.dataframe(df_steps, height=340, hide_index=True, use_container_width=True)
        st.success(f"**Final {method} Estimate ($n = {n_rects}$):** **`{est_area:.4f}` {prob['units']}**")

else:
    # Table-based problems (Problems 9, 10, 11, 12)
    est_area, poly_recs, samp_recs, df_steps = compute_table_riemann(prob["t"], prob["y"], method)
    l_val, _, _, _ = compute_table_riemann(prob["t"], prob["y"], "Left Endpoints")
    r_val, _, _, _ = compute_table_riemann(prob["t"], prob["y"], "Right Endpoints")
    t_val, _, _, _ = compute_table_riemann(prob["t"], prob["y"], "Trapezoid Method")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric(f"Selected ({method})", f"{est_area:,.2f} {prob['units']}")
    m2.metric("Left Endpoints Sum (L)", f"{l_val:,.2f}")
    m3.metric("Right Endpoints Sum (R)", f"{r_val:,.2f}")
    m4.metric("Trapezoid Method Sum (T)", f"{t_val:,.2f}")

    left_col, right_col = st.columns([1.4, 1])
    with left_col:
        curve_recs = [{"x": float(tx), "y": float(ty)} for tx, ty in zip(prob["t"], prob["y"])]
        render_riemann_visual(
            curve_recs, poly_recs, samp_recs,
            prob["x_label"], prob["y_label"],
            f"{selected_prob_name} — {method} ({est_area:,.2f} {prob['units']})",
            is_table=True
        )

    with right_col:
        st.subheader("📋 Worksheet Data & Step-by-Step Terms")
        st.dataframe(df_steps, height=320, hide_index=True, use_container_width=True)
        st.success(f"**Final {method} Estimate:** **`{est_area:,.2f}` {prob['units']}**")

with st.expander("💡 Guided Worksheet Solution & Conceptual Explanation", expanded=True):
    st.markdown(prob["guided_notes"])
