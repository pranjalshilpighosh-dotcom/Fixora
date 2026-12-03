import random
import sqlite3
import time
import streamlit as st

st.set_page_config(page_title="Fixora", page_icon="🔧", layout="wide")

# PREMIUM COLOR THEORY
# Primary: Deep Navy - Trust
# Accent: Premium Gold - Premium Feel
# Success: Emerald - Money & Success
# Background: Soft Off-White - Eye Comfort

st.markdown("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet">

<style>
.stApp {
    background: #F8FAFC;
    color: #0F172A;
}

/* Headings in Gold */
h1, h2, h3, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
    color: #D97706 !important;
    font-weight: 800 !important;
}

/* Input labels & general labels */
label, .stCheckbox label, .stRadio label, .stSelectbox label, .stTextInput label, .stNumberInput label, .stSlider label {
    color: #0F172A !important;
    font-weight: 600 !important;
}

/* Horizontal radio navigation tabs styled with gold active/text */
div[role="radiogroup"] > label {
    background: #0F172A !important;
    color: #F59E0B !important;
    padding: 8px 16px !important;
    border-radius: 10px !important;
    border: 1px solid #F59E0B !important;
    margin-right: 8px !important;
    font-weight: 700 !important;
}
div[role="radiogroup"] > label p,
div[role="radiogroup"] > label span,
div[role="radiogroup"] > label div {
    color: #F59E0B !important;
    font-weight: 700 !important;
}

/* Buttons */
.stButton > button {
    background: #0F172A !important;
    color: #F59E0B !important;
    border: 1px solid #F59E0B !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
}
.stButton > button p {
    color: #F59E0B !important;
}

.topbar {
    background: #0F172A;
    padding: 16px 22px;
    border-radius: 12px;
    color: white;
    font-weight: 800;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 18px;
    border-bottom: 3px solid #F59E0B;
}
.topbar span.gold { color: #F59E0B; }
.topbar span.sub { font-size: 13px; font-weight: 500; color: #FDE68A; }

.banner {
    background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 50%, #0F172A 100%);
    padding: 28px;
    border-radius: 18px;
    color: white;
    text-align: center;
    border: 1px solid #F59E0B;
}
.banner h1 { font-size: 42px; margin: 0; color: #F59E0B !important; letter-spacing: 2px; }
.banner p { color: #FEF3C7; margin: 6px 0 0 0; }

.card {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #E2E8F0;
    border-left: 5px solid #F59E0B;
    box-shadow: 0 8px 20px rgba(15,23,42,0.08);
    margin-bottom: 12px;
    color: #0F172A;
}
.card h3 {
    color: #D97706 !important;
    margin-top: 0;
}
.price { color: #059669; font-weight: 800; font-size: 24px; }
.breakdown {
    background: #FFFBEB;
    padding: 10px 14px;
    border-radius: 10px;
    border: 1px dashed #F59E0B;
    font-size: 13px;
    color: #78350F;
    margin: 10px 0;
}
.badge {
    background: #FEF3C7;
    color: #B45309;
    padding: 4px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    border: 1px solid #F59E0B;
    margin-left: 8px;
}
.online-pill {
    background: #DCFCE7;
    color: #166534;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    margin-left: 6px;
}
.offline-pill {
    background: #FEE2E2;
    color: #991B1B;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    margin-left: 6px;
}
.livebox {
    background: #0F172A;
    padding: 18px;
    border-radius: 16px;
    border: 2px solid #F59E0B;
    color: #FEF3C7;
}
.livebox h3 {
    color: #F59E0B !important;
    margin-top: 0;
}
.otpbox {
    background: #0F172A;
    color: #F59E0B;
    padding: 14px;
    border-radius: 14px;
    text-align: center;
    font-size: 30px;
    font-weight: 800;
    letter-spacing: 8px;
    border: 1px solid #F59E0B;
}
.footer-royal-pink {
    margin-top: 34px;
    padding: 18px 24px;
    background: #0F172A;
    border-radius: 16px;
    border-top: 3px solid #EC4899;
    text-align: center;
    color: #F472B6;
    font-family: 'Great Vibes', 'Brush Script MT', cursive;
    font-size: 38px;
    font-weight: 400;
    letter-spacing: 2px;
    text-shadow: 0 2px 10px rgba(244, 114, 182, 0.35);
}
</style>
""", unsafe_allow_html=True)

SERVICES = ["Plumber", "Electrician", "Mason", "Carpenter", "Painter", "AC Mechanic"]
DB_PATH = "fixora.db"


# --- DATABASE LAYER (SQLite) ---
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS workers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            work TEXT NOT NULL,
            area TEXT NOT NULL,
            phone TEXT NOT NULL,
            price INTEGER NOT NULL,
            inspection_fee INTEGER NOT NULL DEFAULT 50,
            vehicle TEXT NOT NULL,
            exp TEXT NOT NULL,
            rating REAL NOT NULL DEFAULT 5.0,
            jobs INTEGER NOT NULL DEFAULT 0,
            is_online INTEGER NOT NULL DEFAULT 1
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            worker_id INTEGER,
            worker_name TEXT NOT NULL,
            work TEXT NOT NULL,
            base_price INTEGER NOT NULL,
            inspection_fee INTEGER NOT NULL,
            emergency_fee INTEGER NOT NULL,
            total_price INTEGER NOT NULL,
            customer_name TEXT NOT NULL,
            address TEXT NOT NULL,
            payment TEXT NOT NULL,
            status TEXT NOT NULL,
            rating REAL
        )
    """)
    conn.commit()
    conn.close()


def add_worker_db(name, work, area, phone, price, inspection_fee, vehicle, exp):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO workers (name, work, area, phone, price, inspection_fee, vehicle, exp, rating, jobs, is_online)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 5.0, 0, 1)
    """, (name, work, area, phone, price, inspection_fee, vehicle, exp))
    conn.commit()
    conn.close()


def get_workers_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM workers ORDER BY id DESC")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def set_worker_online_db(worker_id, is_online):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("UPDATE workers SET is_online = ? WHERE id = ?", (1 if is_online else 0, worker_id))
    conn.commit()
    conn.close()


def create_booking_db(worker, base_price, inspection_fee, emergency_fee, total_price, customer_name, address, payment):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO bookings (
            worker_id, worker_name, work, base_price, inspection_fee, emergency_fee,
            total_price, customer_name, address, payment, status, rating
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Booked', NULL)
    """, (
        worker["id"], worker["name"], worker["work"], base_price, inspection_fee,
        emergency_fee, total_price, customer_name, address, payment
    ))
    booking_id = cur.lastrowid
    conn.commit()
    conn.close()
    return booking_id


def get_bookings_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM bookings ORDER BY id DESC")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def complete_booking_db(booking_id, worker_id, rating_val):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("UPDATE bookings SET status = 'Completed', rating = ? WHERE id = ?", (rating_val, booking_id))

    cur.execute("SELECT rating, jobs FROM workers WHERE id = ?", (worker_id,))
    w_row = cur.fetchone()
    if w_row:
        old_rating, old_jobs = w_row
        new_jobs = old_jobs + 1
        new_rating = round(((old_rating * old_jobs) + rating_val) / new_jobs, 1) if old_jobs > 0 else round(rating_val, 1)
        cur.execute("UPDATE workers SET rating = ?, jobs = ? WHERE id = ?", (new_rating, new_jobs, worker_id))

    conn.commit()
    conn.close()


def cancel_booking_db(booking_id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("UPDATE bookings SET status = 'Cancelled' WHERE id = ?", (booking_id,))
    conn.commit()
    conn.close()


init_db()

# Session State for active service tracking UI
if "tracking" not in st.session_state:
    st.session_state.tracking = None
if "active_booking_id" not in st.session_state:
    st.session_state.active_booking_id = None
if "otp" not in st.session_state:
    st.session_state.otp = None
if "selected_service" not in st.session_state:
    st.session_state.selected_service = "Plumber"
if "nav_tab" not in st.session_state:
    st.session_state.nav_tab = "Book Worker"

# --- TOPBAR & BANNER ---
st.markdown(
    '<div class="topbar">'
    '<span class="gold">🔧 Fixora</span>'
    '<span class="sub">Local Skilled Worker Marketplace • Transparent Pricing • OTP Safety</span>'
    '<span class="gold">24/7 Service</span>'
    '</div>',
    unsafe_allow_html=True,
)
st.write("")
st.markdown(
    '<div class="banner">'
    '<h1>Fixora</h1>'
    '<p>Home & Local Services — Plumber, Electrician, Mason, Carpenter, Painter & AC Mechanic</p>'
    '<p>Verified Skilled Workers • Clear Price Breakdown • Safe Service OTP</p>'
    '</div>',
    unsafe_allow_html=True,
)
st.write("")

# --- QUICK SERVICE SELECTOR ---
st.markdown('<p style="color:#D97706; font-weight:800; margin-bottom:6px;">Quick Services (click to filter)</p>', unsafe_allow_html=True)
service_icons = {
    "Plumber": "🔧",
    "Electrician": "⚡",
    "Mason": "🧱",
    "Carpenter": "🪑",
    "Painter": "🎨",
    "AC Mechanic": "❄️",
}
cols = st.columns(6)
for idx, srv in enumerate(SERVICES):
    label = f"{service_icons[srv]}\n{srv}"
    if cols[idx].button(label, key=f"srv_btn_{srv}", use_container_width=True):
        st.session_state.selected_service = srv
        st.session_state.nav_tab = "Book Worker"
        st.rerun()

st.write("---")

# --- ACTIVE SERVICE VISIT TRACKING ---
if st.session_state.tracking:
    t = st.session_state.tracking
    if st.session_state.otp is None:
        st.session_state.otp = random.randint(1000, 9999)

    st.markdown(
        f'<div class="livebox">'
        f'<h3>👷 {t["name"]} ({t["work"]}) is Assigned & On The Way!</h3>'
        f'<p><b>Service:</b> {t["work"]} | <b>Total Charge:</b> Rs {t["total_price"]} | '
        f'<b>Phone:</b> {t["phone"]} | <b>Area:</b> {t["area"]}</p>'
        f'<p>🛠️ Booking Confirmed ➡️ Technician Assigned ➡️ Heading to Your Address ➡️ Start Work with OTP</p>'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.write("")
    st.progress(70)

    col_otp, col_act = st.columns([1, 1])
    with col_otp:
        st.markdown('<p style="color:#D97706; font-weight:700;">Share this Service OTP when the worker arrives:</p>', unsafe_allow_html=True)
        st.markdown(f'<div class="otpbox">{st.session_state.otp}</div>', unsafe_allow_html=True)

    with col_act:
        st.markdown('<p style="color:#D97706; font-weight:700;">Complete or Cancel Service Visit:</p>', unsafe_allow_html=True)
        rating_val = st.slider("Rate worker after work is done", 1.0, 5.0, 5.0, 0.5, key="live_rating")
        c_done, c_cancel = st.columns(2)
        with c_done:
            if st.button("✅ Work Completed", use_container_width=True):
                if st.session_state.active_booking_id:
                    complete_booking_db(st.session_state.active_booking_id, t["id"], rating_val)
                st.session_state.tracking = None
                st.session_state.active_booking_id = None
                st.session_state.otp = None
                st.success("Work completed and rating saved!")
                st.balloons()
                st.rerun()
        with c_cancel:
            if st.button("❌ Cancel Booking", use_container_width=True):
                if st.session_state.active_booking_id:
                    cancel_booking_db(st.session_state.active_booking_id)
                st.session_state.tracking = None
                st.session_state.active_booking_id = None
                st.session_state.otp = None
                st.rerun()

    st.write("---")

# --- NAVIGATION ---
tabs = ["Book Worker", "Join as Worker", "Worker Portal", "My Bookings"]
choice = st.radio(
    "Navigation",
    tabs,
    index=tabs.index(st.session_state.nav_tab),
    horizontal=True,
    label_visibility="collapsed",
)
st.session_state.nav_tab = choice

all_workers = get_workers_db()

# --- TAB 1: BOOK WORKER ---
if choice == "Book Worker":
    st.subheader("Available Skilled Workers Near You")

    f1, f2, f3, f4 = st.columns([2, 2, 1.5, 1.5])
    with f1:
        work_search = st.selectbox(
            "Select Service",
            SERVICES,
            index=SERVICES.index(st.session_state.selected_service),
        )
        st.session_state.selected_service = work_search
    with f2:
        area_search = st.text_input("Filter by Area (optional)", placeholder="e.g., Salt Lake, Howrah...")
    with f3:
        max_price = st.number_input("Max Total Budget (Rs)", min_value=50, max_value=100000, value=1500, step=50)
    with f4:
        st.write("")
        st.write("")
        ignore_budget = st.checkbox("Any Budget", value=False)

    p1, p2, p3 = st.columns([2, 2, 1.5])
    with p1:
        customer_name = st.text_input("Your Name *", placeholder="Enter your name")
    with p2:
        customer_addr = st.text_input("Your Address *", placeholder="House/Flat no., Street, Area")
    with p3:
        st.write("")
        st.write("")
        urgent_job = st.checkbox("Urgent / Same-Hour (+Rs 100)", value=False)

    emergency_fee = 100 if urgent_job else 0

    online_workers = [w for w in all_workers if w["is_online"] == 1]
    matched = []
    for w in online_workers:
        est_total = w["price"] + w["inspection_fee"] + emergency_fee
        if (
            w["work"] == work_search
            and (not area_search.strip() or area_search.strip().lower() in w["area"].lower())
            and (ignore_budget or est_total <= max_price)
        ):
            w_copy = dict(w)
            w_copy["emergency_fee"] = emergency_fee
            w_copy["total_price"] = est_total
            matched.append(w_copy)

    st.write("")

    if not all_workers:
        st.info(
            "No workers are registered on Fixora yet. "
            "Go to *Join as Worker* to add real workers."
        )
    elif not matched:
        st.info(
            f"No online {work_search} matches your current filter. "
            "Try ticking *Any Budget, clearing the area filter, or checking **Worker Portal* to set workers Online."
        )
    else:
        for idx, w in enumerate(matched):
            st.markdown(
                f"""
                <div class="card">
                    <h3>👷 {w['name']} <span class="badge">★ SKILLED WORKER</span><span class="online-pill">● AVAILABLE</span></h3>
                    <p>⭐ {w['rating']} ({w['jobs']} jobs completed) | {w['exp']} | Commute: {w['vehicle']}</p>
                    <p><b>{w['work']}</b> | Area: {w['area']} | Phone: {w['phone']}</p>
                    <div class="breakdown">
                        <b>Service Estimate:</b> Base Charge Rs {w['price']} + Inspection/Visit Rs {w['inspection_fee']}
                        {f" + Urgent Fee Rs {w['emergency_fee']}" if w['emergency_fee'] > 0 else ""}
                    </div>
                    <p style="margin-bottom:4px;"><span class="price">Total: Rs {w['total_price']}</span></p>
                    <p style="color:#059669; font-size:13px; margin-bottom:0;">✅ Ready for Visit • ✅ OTP Verified Work</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            a, b, c, d = st.columns([1.4, 1.4, 1.2, 2])
            with a:
                if st.button("Book Worker", key=f"book_{w['id']}_{idx}", use_container_width=True):
                    if not customer_name.strip() or not customer_addr.strip():
                        st.warning("Please enter Your Name and Address above before booking.")
                    else:
                        with st.spinner("Confirming worker booking on Fixora..."):
                            time.sleep(0.5)
                        selected_pay = st.session_state.get(f"pay_{w['id']}_{idx}", "Cash")
                        b_id = create_booking_db(
                            worker=w,
                            base_price=w["price"],
                            inspection_fee=w["inspection_fee"],
                            emergency_fee=w["emergency_fee"],
                            total_price=w["total_price"],
                            customer_name=customer_name.strip(),
                            address=customer_addr.strip(),
                            payment=selected_pay,
                        )
                        st.session_state.active_booking_id = b_id
                        st.session_state.tracking = w
                        st.session_state.otp = random.randint(1000, 9999)
                        st.success(f"Booking Confirmed! {w['name']} has been assigned.")
                        st.balloons()
                        st.rerun()

            with b:
                if st.button("Visit Status", key=f"track_{w['id']}_{idx}", use_container_width=True):
                    st.session_state.tracking = w
                    st.rerun()

            with c:
                if st.button("Call", key=f"call_{w['id']}_{idx}", use_container_width=True):
                    st.info(f"📞 Call *{w['name']}* at *{w['phone']}*")

            with d:
                pay_col1, pay_col2 = st.columns([2, 1])
                with pay_col1:
                    pay = st.selectbox(
                        "Payment",
                        ["Cash", "UPI", "Card"],
                        key=f"pay_{w['id']}_{idx}",
                        label_visibility="collapsed",
                    )
                with pay_col2:
                    if st.button("Select", key=f"paybtn_{w['id']}_{idx}", use_container_width=True):
                        st.success(f"{pay} selected")

# --- TAB 2: JOIN AS WORKER ---
elif choice == "Join as Worker":
    st.subheader("Register as a Skilled Worker on Fixora")
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Full Name *")
        work = st.selectbox("Profession / Trade", SERVICES, index=SERVICES.index(st.session_state.selected_service))
        area = st.text_input("Work Area / Locality *")
        vehicle = st.selectbox("How Do You Commute?", ["Bike", "Cycle", "On Foot", "Auto"])
    with c2:
        phone = st.text_input("Phone Number *")
        price = st.number_input("Base Service Charge (Rs)", min_value=50, max_value=100000, value=400, step=50)
        inspection_fee = st.number_input("Inspection / Visit Charge (Rs)", min_value=0, max_value=5000, value=50, step=10)
        exp = st.text_input("Work Experience (e.g., 5 years)")

    st.markdown(
        f'<p style="color:#D97706; font-weight:700;">Estimated starting charge shown to customers: Rs {int(price) + int(inspection_fee)}</p>',
        unsafe_allow_html=True,
    )

    if st.button("Register Worker", use_container_width=True):
        if name.strip() and phone.strip() and area.strip():
            add_worker_db(
                name=name.strip(),
                work=work,
                area=area.strip(),
                phone=phone.strip(),
                price=int(price),
                inspection_fee=int(inspection_fee),
                vehicle=vehicle,
                exp=exp.strip() if exp.strip() else "Experienced",
            )
            st.session_state.selected_service = work
            st.success(f"{name} has been registered on Fixora under {work} and is now Available.")
            st.balloons()
        else:
            st.error("Please fill Full Name, Work Area, and Phone Number.")

# --- TAB 3: WORKER PORTAL ---
elif choice == "Worker Portal":
    st.subheader("Worker Duty Status (Available / Off Duty)")
    if not all_workers:
        st.info("No workers registered on Fixora yet. Add workers in *Join as Worker*.")
    else:
        for w in all_workers:
            col_info, col_toggle = st.columns([3, 1])
            with col_info:
                status_badge = (
                    '<span class="online-pill">● AVAILABLE</span>'
                    if w["is_online"] == 1
                    else '<span class="offline-pill">● OFF DUTY</span>'
                )
                st.markdown(
                    f'<div class="card" style="padding:14px 18px;">'
                    f'👷 <b style="color:#D97706;">{w["name"]}</b> {status_badge} — '
                    f'<b>{w["work"]}</b> | Area: {w["area"]} | '
                    f'Base: Rs {w["price"]} (+Rs {w["inspection_fee"]} visit) | ⭐ {w["rating"]} ({w["jobs"]} jobs)'
                    f'</div>',
                    unsafe_allow_html=True,
                )
            with col_toggle:
                current_online = bool(w["is_online"] == 1)
                new_online = st.toggle(
                    "On Duty",
                    value=current_online,
                    key=f"toggle_online_{w['id']}",
                )
                if new_online != current_online:
                    set_worker_online_db(w["id"], new_online)
                    st.rerun()

# --- TAB 4: MY BOOKINGS ---
elif choice == "My Bookings":
    st.subheader("Service Booking History")
    bookings = get_bookings_db()
    if not bookings:
        st.info("No service bookings on Fixora yet.")
    else:
        for b in bookings:
            emoji = {"Booked": "🛠️", "Completed": "✅", "Cancelled": "⚠️"}.get(b["status"], "📋")
            rating_str = f" | Rated: ⭐ {b['rating']}" if b["rating"] is not None else ""
            st.markdown(
                f"""
                <div class="card">
                    <b>{emoji} <span style="color:#D97706;">{b['worker_name']}</span></b> ({b['work']}) — <span style="color:#059669; font-weight:700;">Total Rs {b['total_price']}</span>
                    <br><small>Breakdown: Base Rs {b['base_price']} + Visit Rs {b['inspection_fee']} + Urgent Rs {b['emergency_fee']}</small>
                    <br><small>Customer: {b['customer_name']} ({b['address']}) | Payment: {b['payment']} | Status: <b>{b['status']}</b>{rating_str}</small>
                </div>
                """,
                unsafe_allow_html=True,
            )

# --- BOTTOM ROYAL PINK SCRIPT FOOTER ---
st.markdown(
    '<div class="footer-royal-pink">Pranjal Ghosh</div>',
    unsafe_allow_html=True,
)