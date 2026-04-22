
import streamlit as st
import sqlite3
from contextlib import closing
from datetime import datetime, date
from zoneinfo import ZoneInfo
import hashlib
import uuid
import pandas as pd

DB_PATH = "laundromat_app.db"
PACIFIC = ZoneInfo("America/Los_Angeles")

TEXT = {
    "en": {
        "app_title": "EZ Coin Laundry",
        "login_english": "Login English",
        "login_spanish": "Login Spanish",
        "username": "Username",
        "password": "Password",
        "sign_in": "Sign In",
        "biometric": "Use Face ID / Biometric",
        "logout": "Logout",
        "main_menu": "Main Menu",
        "sales": "Sales",
        "customer_count": "Customer Count",
        "change_given": "Change Given",
        "bathroom": "Bathroom",
        "close_day": "Close Day",
        "daily_overview": "Daily Overview",
        "purchases_refunds": "Purchases & Refunds",
        "reports": "Reports",
        "admin": "Admin",
        "inventory_received": "Inventory Received",
        "product": "Product",
        "done": "Done",
        "save": "Save",
        "back": "Back",
        "return_to_menu": "Return to Menu",
        "cancel": "Cancel",
        "sale_summary": "Sale Summary",
        "confirm_save_sale": "Confirm / Save Sale",
        "back_to_edit": "Back to Edit",
        "cancel_sale": "Cancel Sale",
        "sale_saved": "Sale saved",
        "total_collected": "Total collected",
        "total_to_collect": "Total to Collect",
        "products_sold_today": "Products Sold Today",
        "customer_count_entries": "Customer Count Entries",
        "change_given_entries": "Change Given Entries",
        "bathroom_entries": "Bathroom Entries",
        "summary": "Summary",
        "product_sales": "Product Sales",
        "products_sold_count": "Products Sold (Count)",
        "bathroom_sales": "Bathroom Sales",
        "total_sales": "Total Sales",
        "purchases": "Purchases",
        "refunds": "Refunds",
        "starting_cash": "Starting Cash",
        "money_on_hand": "Money on Hand",
        "expected_money_on_hand": "Expected Money on Hand",
        "over_short": "Over / Short",
        "notes": "Notes",
        "confirm_close_day": "Confirm Close Day",
        "add_adjustment": "Add Adjustment",
        "cash_coin_adjustments": "Cash / Coin Adjustments",
        "type": "Type",
        "purchase": "Purchase",
        "refund": "Refund",
        "category": "Category",
        "amount": "Amount",
        "description": "Description",
        "add_receipt": "Add receipt?",
        "yes": "Yes",
        "no": "No",
        "machine_number": "Machine Number",
        "customer_name": "Customer Name",
        "customer_phone": "Customer Phone",
        "issue_code": "Issue Code",
        "amount_refunded": "Amount Refunded",
        "issue_description": "Issue Description",
        "comment": "Comment",
        "inventory_units": "Inventory Units",
        "units_per_case": "Units Per Case",
        "cases_received": "Cases Received",
        "recorded_by": "Recorded By",
        "timestamp": "Timestamp",
        "status": "Status",
        "qty": "Qty",
        "line_total": "Line Total",
        "unit_price": "Unit Price",
        "insufficient_permissions": "You do not have permission to access this page.",
        "day_closed": "This day is closed.",
        "enter_value": "Enter a value greater than zero.",
        "no_items_selected": "No items selected.",
        "entry_voided": "Entry voided.",
        "display_order": "Display Order",
        "active": "Active",
        "role": "Role",
        "reopen_day": "Reopen Day",
        "reopen_reason": "Reopen Reason",
        "day_reopened": "Day reopened",
        "language": "Language",
        "day_status": "Day Status",
        "open": "Open",
        "closed": "Closed",
        "date": "Date",
        "day_of_week": "Day of Week",
        "customer_count_saved": "Customer count saved",
        "bathroom_saved": "Bathroom entry saved",
        "change_saved": "Change entry saved",
        "purchase_saved": "Purchase saved",
        "refund_saved": "Refund saved",
        "inventory_saved": "Inventory receipt saved",
        "closeout_saved": "Day closed",
        "cumulative_activity": "Cumulative Activity",
        "export_excel": "Export to Excel",
        "products": "Products",
        "users": "Users",
        "settings": "Settings",
        "edit_product": "Edit Product",
        "add_product": "Add Product",
        "edit_user": "Edit User",
        "add_user": "Add User",
        "starting_rolled_coin_reserve": "Starting Rolled Coin Reserve",
        "sales_home": "Sales Home",
        "beverages": "Beverages",
        "other": "Other",
        "close_day_warning": "Re-closing refreshes that day summary instead of adding a duplicate.",
        "void": "Void",
        "void_reason": "Void Reason",
        "face_id_note": "Biometric sign-in is a placeholder button for now.",
    },
    "es": {
        "app_title": "EZ Coin Laundry",
        "login_english": "Iniciar en Inglés",
        "login_spanish": "Iniciar en Español",
        "username": "Usuario",
        "password": "Contraseña",
        "sign_in": "Ingresar",
        "biometric": "Usar Face ID / Biométrico",
        "logout": "Cerrar sesión",
        "main_menu": "Menú Principal",
        "sales": "Ventas",
        "customer_count": "Conteo de Clientes",
        "change_given": "Cambio Entregado",
        "bathroom": "Baño",
        "close_day": "Cerrar Día",
        "daily_overview": "Resumen Diario",
        "purchases_refunds": "Compras y Reembolsos",
        "reports": "Reportes",
        "admin": "Admin",
        "inventory_received": "Inventario Recibido",
        "product": "Producto",
        "done": "Hecho",
        "save": "Guardar",
        "back": "Regresar",
        "return_to_menu": "Regresar al Menú",
        "cancel": "Cancelar",
        "sale_summary": "Resumen de Venta",
        "confirm_save_sale": "Confirmar / Guardar Venta",
        "back_to_edit": "Regresar a Editar",
        "cancel_sale": "Cancelar Venta",
        "sale_saved": "Venta guardada",
        "total_collected": "Total cobrado",
        "total_to_collect": "Total a Cobrar",
        "products_sold_today": "Productos Vendidos Hoy",
        "customer_count_entries": "Entradas de Conteo de Clientes",
        "change_given_entries": "Entradas de Cambio Entregado",
        "bathroom_entries": "Entradas de Baño",
        "summary": "Resumen",
        "product_sales": "Ventas de Productos",
        "products_sold_count": "Productos Vendidos (Cantidad)",
        "bathroom_sales": "Ventas de Baño",
        "total_sales": "Ventas Totales",
        "purchases": "Compras",
        "refunds": "Reembolsos",
        "starting_cash": "Efectivo Inicial",
        "money_on_hand": "Dinero en Mano",
        "expected_money_on_hand": "Dinero Esperado en Mano",
        "over_short": "Sobrante / Faltante",
        "notes": "Notas",
        "confirm_close_day": "Confirmar Cierre del Día",
        "add_adjustment": "Agregar Ajuste",
        "cash_coin_adjustments": "Ajustes de Efectivo / Moneda",
        "type": "Tipo",
        "purchase": "Compra",
        "refund": "Reembolso",
        "category": "Categoría",
        "amount": "Monto",
        "description": "Descripción",
        "add_receipt": "¿Agregar recibo?",
        "yes": "Sí",
        "no": "No",
        "machine_number": "Número de Máquina",
        "customer_name": "Nombre del Cliente",
        "customer_phone": "Teléfono del Cliente",
        "issue_code": "Código de Problema",
        "amount_refunded": "Monto Reembolsado",
        "issue_description": "Descripción del Problema",
        "comment": "Comentario",
        "inventory_units": "Unidades de Inventario",
        "units_per_case": "Unidades por Caja",
        "cases_received": "Cajas Recibidas",
        "recorded_by": "Registrado Por",
        "timestamp": "Marca de Tiempo",
        "status": "Estado",
        "qty": "Cant.",
        "line_total": "Total de Línea",
        "unit_price": "Precio Unitario",
        "insufficient_permissions": "No tiene permiso para acceder a esta página.",
        "day_closed": "Este día está cerrado.",
        "enter_value": "Ingrese un valor mayor que cero.",
        "no_items_selected": "No hay productos seleccionados.",
        "entry_voided": "Entrada anulada.",
        "display_order": "Orden de Pantalla",
        "active": "Activo",
        "role": "Rol",
        "reopen_day": "Reabrir Día",
        "reopen_reason": "Razón para Reabrir",
        "day_reopened": "Día reabierto",
        "language": "Idioma",
        "day_status": "Estado del Día",
        "open": "Abierto",
        "closed": "Cerrado",
        "date": "Fecha",
        "day_of_week": "Día de la Semana",
        "customer_count_saved": "Conteo de clientes guardado",
        "bathroom_saved": "Entrada de baño guardada",
        "change_saved": "Entrada de cambio guardada",
        "purchase_saved": "Compra guardada",
        "refund_saved": "Reembolso guardado",
        "inventory_saved": "Recepción de inventario guardada",
        "closeout_saved": "Día cerrado",
        "cumulative_activity": "Actividad Acumulada",
        "export_excel": "Exportar a Excel",
        "products": "Productos",
        "users": "Usuarios",
        "settings": "Configuración",
        "edit_product": "Editar Producto",
        "add_product": "Agregar Producto",
        "edit_user": "Editar Usuario",
        "add_user": "Agregar Usuario",
        "starting_rolled_coin_reserve": "Reserva Inicial de Moneda Enrollada",
        "sales_home": "Inicio de Ventas",
        "beverages": "Bebidas",
        "other": "Otro",
        "close_day_warning": "Al cerrar de nuevo, se actualiza el resumen del día y no se agrega un duplicado.",
        "void": "Anular",
        "void_reason": "Razón de Anulación",
        "face_id_note": "El acceso biométrico es un botón de muestra por ahora.",
    },
}

PRODUCTS = [
    ("P001", "Tide polvo", "Product", 2.50, 24, 1),
    ("P002", "Roma", "Product", 2.50, 24, 2),
    ("P003", "Ariel", "Product", 2.50, 24, 3),
    ("P004", "Tide 10oz", "Product", 2.50, 24, 4),
    ("P005", "Gain 10oz", "Product", 2.50, 24, 5),
    ("P006", "Tide Grande", "Product", 7.50, 12, 6),
    ("P007", "Gain Grande", "Product", 7.50, 12, 7),
    ("P008", "Tide 24", "Product", 6.50, 12, 8),
    ("P009", "Awesome", "Product", 2.50, 24, 9),
    ("P010", "Suavitel Sheet", "Product", 2.50, 24, 10),
    ("P011", "Gain Sheet", "Product", 2.50, 24, 11),
    ("P012", "Downey Grande", "Product", 4.00, 12, 12),
    ("P013", "Downey Intense", "Product", 2.50, 24, 13),
    ("P014", "Suavitel azul", "Product", 2.50, 24, 14),
    ("P015", "Suavitel Sol", "Product", 2.50, 24, 15),
    ("P016", "Clorox", "Product", 2.50, 24, 16),
    ("P017", "Soillove", "Product", 2.50, 24, 17),
    ("P018", "Bag", "Other", 1.00, 100, 18),
    ("P019", "Soda", "Beverage", 1.50, 24, 19),
    ("P020", "Water", "Beverage", 1.25, 24, 20),
]

PURCHASE_CATEGORIES = ["Toilet paper", "Bleach", "Cleaning supplies", "Clean rags", "Other"]
REFUND_ISSUES = ["Too many clothes", "Too much soap", "Drained too quickly", "Did not spin", "Not enough water"]
ADJUSTMENT_TYPES = ["Cash Added", "Cash Taken", "Coin Added", "Coin Taken"]
VOIDABLE = {
    "sale": ("sales_lines", "product_name", "line_total"),
    "customer": ("customer_count_entries", "count_added", None),
    "bathroom": ("bathroom_entries", "bathroom_count", "sales_amount"),
    "change": ("change_given_entries", "amount", None),
    "purchase_refund": ("purchase_refund_entries", "entry_type", "amount"),
    "adjustment": ("cash_adjustments", "adjustment_type", "amount"),
}

def t(key: str) -> str:
    return TEXT[st.session_state.get("lang", "en")].get(key, key)

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def now_pt() -> datetime:
    return datetime.now(PACIFIC)

def now_iso() -> str:
    return now_pt().replace(microsecond=0).isoformat()

def today_iso() -> str:
    return now_pt().date().isoformat()

def fmt_ts(value: str) -> str:
    try:
        dt = datetime.fromisoformat(value)
        return dt.astimezone(PACIFIC).strftime("%Y-%m-%d %I:%M %p")
    except Exception:
        return value

def fmt_time_only(value: str) -> str:
    try:
        dt = datetime.fromisoformat(value)
        return dt.astimezone(PACIFIC).strftime("%I:%M %p")
    except Exception:
        return value

def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def current_user():
    return st.session_state.get("user", "")

def current_role():
    return st.session_state.get("role", "")

def require_role(*roles):
    if current_role() not in roles:
        st.error(t("insufficient_permissions"))
        st.stop()

def init_db():
    with closing(get_conn()) as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL,
            active INTEGER NOT NULL DEFAULT 1,
            biometric_enabled INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit_sale_price REAL NOT NULL,
            units_per_case INTEGER DEFAULT 0,
            inventory_units INTEGER DEFAULT 0,
            active INTEGER NOT NULL DEFAULT 1,
            display_order INTEGER NOT NULL DEFAULT 999
        );

        CREATE TABLE IF NOT EXISTS sales_lines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            business_date TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            product_id TEXT NOT NULL,
            product_name TEXT NOT NULL,
            unit_price REAL NOT NULL,
            qty INTEGER NOT NULL,
            line_total REAL NOT NULL,
            entered_by TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Saved',
            voided_by TEXT,
            voided_timestamp TEXT,
            void_reason TEXT
        );

        CREATE TABLE IF NOT EXISTS customer_count_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            business_date TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            count_added INTEGER NOT NULL,
            recorded_by TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Saved',
            voided_by TEXT,
            voided_timestamp TEXT,
            void_reason TEXT
        );

        CREATE TABLE IF NOT EXISTS bathroom_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            business_date TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            bathroom_count INTEGER NOT NULL,
            sales_amount REAL NOT NULL,
            recorded_by TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Saved',
            voided_by TEXT,
            voided_timestamp TEXT,
            void_reason TEXT
        );

        CREATE TABLE IF NOT EXISTS change_given_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            business_date TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            amount REAL NOT NULL,
            recorded_by TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Saved',
            voided_by TEXT,
            voided_timestamp TEXT,
            void_reason TEXT
        );

        CREATE TABLE IF NOT EXISTS purchase_refund_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            business_date TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            entry_type TEXT NOT NULL,
            category TEXT,
            amount REAL NOT NULL,
            description TEXT,
            receipt_image_name TEXT,
            receipt_image_bytes BLOB,
            machine_number INTEGER,
            customer_name TEXT,
            customer_phone TEXT,
            issue_code TEXT,
            issue_description TEXT,
            comment TEXT,
            recorded_by TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Saved',
            voided_by TEXT,
            voided_timestamp TEXT,
            void_reason TEXT
        );

        CREATE TABLE IF NOT EXISTS inventory_receipts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            receipt_id TEXT NOT NULL,
            business_date TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            product_id TEXT NOT NULL,
            product_name TEXT NOT NULL,
            units_per_case INTEGER NOT NULL,
            cases_received INTEGER NOT NULL,
            units_added INTEGER NOT NULL,
            recorded_by TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Saved'
        );

        CREATE TABLE IF NOT EXISTS cash_adjustments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            business_date TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            adjustment_type TEXT NOT NULL,
            amount REAL NOT NULL,
            note TEXT,
            recorded_by TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Saved',
            voided_by TEXT,
            voided_timestamp TEXT,
            void_reason TEXT
        );

        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT
        );

        CREATE TABLE IF NOT EXISTS day_close (
            business_date TEXT PRIMARY KEY,
            closed_timestamp TEXT NOT NULL,
            closed_by TEXT NOT NULL,
            product_sales REAL NOT NULL,
            products_sold_count INTEGER NOT NULL,
            bathroom_sales REAL NOT NULL,
            total_sales REAL NOT NULL,
            customer_count INTEGER NOT NULL,
            change_given REAL NOT NULL,
            purchases REAL NOT NULL,
            refunds REAL NOT NULL,
            starting_cash REAL NOT NULL,
            money_on_hand REAL NOT NULL,
            expected_money_on_hand REAL NOT NULL,
            over_short REAL NOT NULL,
            notes TEXT,
            status TEXT NOT NULL DEFAULT 'Closed'
        );

        CREATE TABLE IF NOT EXISTS day_reopen_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            business_date TEXT NOT NULL,
            reopened_timestamp TEXT NOT NULL,
            reopened_by TEXT NOT NULL,
            reason TEXT
        );
        """)

        # upgrades for older DBs
        columns = [r["name"] for r in conn.execute("PRAGMA table_info(purchase_refund_entries)").fetchall()]
        if columns and "comment" not in columns:
            conn.execute("ALTER TABLE purchase_refund_entries ADD COLUMN comment TEXT")

        if conn.execute("SELECT COUNT(*) c FROM users").fetchone()["c"] == 0:
            conn.execute("INSERT INTO users (username, password_hash, role, biometric_enabled) VALUES (?, ?, ?, ?)", ("admin", hash_password("admin123"), "admin", 1))
            conn.execute("INSERT INTO users (username, password_hash, role, biometric_enabled) VALUES (?, ?, ?, ?)", ("editor", hash_password("editor123"), "editor", 0))
            conn.execute("INSERT INTO users (username, password_hash, role, biometric_enabled) VALUES (?, ?, ?, ?)", ("viewer", hash_password("viewer123"), "viewer", 0))

        if conn.execute("SELECT COUNT(*) c FROM products").fetchone()["c"] == 0:
            conn.executemany(
                """INSERT INTO products
                (product_id, product_name, category, unit_sale_price, units_per_case, inventory_units, active, display_order)
                VALUES (?, ?, ?, ?, ?, 0, 1, ?)""",
                [(pid, name, cat, price, upc, order) for pid, name, cat, price, upc, order in PRODUCTS]
            )

        defaults = {
            "starting_cash_default": "0",
            "starting_rolled_coin_reserve": "0",
        }
        for k, v in defaults.items():
            if conn.execute("SELECT 1 FROM settings WHERE key = ?", (k,)).fetchone() is None:
                conn.execute("INSERT INTO settings (key, value) VALUES (?, ?)", (k, v))
        conn.commit()

def get_setting(key: str, default="0") -> str:
    with closing(get_conn()) as conn:
        row = conn.execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
        return row["value"] if row else default

def set_setting(key: str, value: str):
    with closing(get_conn()) as conn:
        conn.execute(
            "INSERT INTO settings(key, value) VALUES(?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (key, value),
        )
        conn.commit()

def fetch_products(active_only=True):
    with closing(get_conn()) as conn:
        sql = "SELECT * FROM products"
        if active_only:
            sql += " WHERE active = 1"
        sql += " ORDER BY display_order, product_name"
        return conn.execute(sql).fetchall()

def get_day_status(day_str: str) -> str:
    with closing(get_conn()) as conn:
        row = conn.execute("SELECT status FROM day_close WHERE business_date = ?", (day_str,)).fetchone()
        return row["status"] if row else "Open"

def is_day_closed(day_str: str) -> bool:
    return get_day_status(day_str) == "Closed"

def guard_open_day():
    if is_day_closed(today_iso()):
        st.error(t("day_closed"))
        st.stop()

def go(page: str):
    st.session_state.page = page
    st.rerun()

def lang_toggle():
    current = st.session_state.get("lang", "en")
    new_val = st.radio(t("language"), ["en", "es"], index=0 if current == "en" else 1, horizontal=True, format_func=lambda x: "English" if x == "en" else "Español")
    st.session_state.lang = new_val

def page_chrome(title: str):
    top1, top2 = st.columns([3, 2])
    top1.title(title)
    top2.write("")
    top2.write("")
    top2.caption(f"{t('date')}: {today_iso()} | PT")
    lang_toggle()
    st.caption(f"{t('day_status')}: {t('closed') if is_day_closed(today_iso()) else t('open')}")
    nav = st.columns([1,1,1])
    reports_disabled = current_role() not in ["admin", "viewer"]
    admin_disabled = current_role() != "admin"
    if nav[0].button(t("return_to_menu"), use_container_width=True):
        go("main_menu")
    nav[1].button(t("reports"), disabled=reports_disabled, use_container_width=True, key=f"rep_{title}")
    if not reports_disabled and nav[1].button:
        pass
    if nav[2].button(t("logout"), use_container_width=True, key=f"lo_{title}"):
        keep_lang = st.session_state.get("lang", "en")
        st.session_state.clear()
        st.session_state.lang = keep_lang
        go("login")
    extra = st.columns([1,1])
    if extra[0].button(t("reports"), disabled=reports_disabled, use_container_width=True, key=f"reports_alt_{title}"):
        if not reports_disabled:
            go("reports")
    if extra[1].button(t("admin"), disabled=admin_disabled, use_container_width=True, key=f"admin_alt_{title}"):
        if not admin_disabled:
            go("admin")
    st.divider()

def summary_totals(day_str: str):
    with closing(get_conn()) as conn:
        row = {}
        row["product_sales"] = float(conn.execute(
            "SELECT COALESCE(SUM(line_total),0) s FROM sales_lines WHERE business_date = ? AND status != 'Void'", (day_str,)
        ).fetchone()["s"] or 0)
        row["products_sold_count"] = int(conn.execute(
            "SELECT COALESCE(SUM(qty),0) s FROM sales_lines WHERE business_date = ? AND status != 'Void'", (day_str,)
        ).fetchone()["s"] or 0)
        row["bathroom_sales"] = float(conn.execute(
            "SELECT COALESCE(SUM(sales_amount),0) s FROM bathroom_entries WHERE business_date = ? AND status != 'Void'", (day_str,)
        ).fetchone()["s"] or 0)
        row["customer_count"] = int(conn.execute(
            "SELECT COALESCE(SUM(count_added),0) s FROM customer_count_entries WHERE business_date = ? AND status != 'Void'", (day_str,)
        ).fetchone()["s"] or 0)
        row["change_given"] = float(conn.execute(
            "SELECT COALESCE(SUM(amount),0) s FROM change_given_entries WHERE business_date = ? AND status != 'Void'", (day_str,)
        ).fetchone()["s"] or 0)
        row["purchases"] = float(conn.execute(
            "SELECT COALESCE(SUM(amount),0) s FROM purchase_refund_entries WHERE business_date = ? AND entry_type = 'Purchase' AND status != 'Void'", (day_str,)
        ).fetchone()["s"] or 0)
        row["refunds"] = float(conn.execute(
            "SELECT COALESCE(SUM(amount),0) s FROM purchase_refund_entries WHERE business_date = ? AND entry_type = 'Refund' AND status != 'Void'", (day_str,)
        ).fetchone()["s"] or 0)
        row["net_adjustments"] = float(conn.execute("""
            SELECT COALESCE(SUM(
                CASE WHEN adjustment_type IN ('Cash Added','Coin Added') THEN amount
                     WHEN adjustment_type IN ('Cash Taken','Coin Taken') THEN -amount
                     ELSE 0 END
            ),0) s
            FROM cash_adjustments
            WHERE business_date = ? AND status != 'Void'
        """, (day_str,)).fetchone()["s"] or 0)
        row["total_sales"] = row["product_sales"] + row["bathroom_sales"]
        return row

def get_carry_forward_starting_cash(day_str: str) -> float:
    with closing(get_conn()) as conn:
        prior = conn.execute(
            "SELECT money_on_hand FROM day_close WHERE business_date < ? AND status = 'Closed' ORDER BY business_date DESC LIMIT 1",
            (day_str,),
        ).fetchone()
        if prior:
            return float(prior["money_on_hand"])
    return float(get_setting("starting_cash_default", "0"))

def save_customer_count(count: int):
    with closing(get_conn()) as conn:
        conn.execute(
            "INSERT INTO customer_count_entries (business_date, timestamp, count_added, recorded_by, status) VALUES (?, ?, ?, ?, 'Saved')",
            (today_iso(), now_iso(), int(count), current_user()),
        )
        conn.commit()

def save_bathroom(count: int):
    with closing(get_conn()) as conn:
        conn.execute(
            "INSERT INTO bathroom_entries (business_date, timestamp, bathroom_count, sales_amount, recorded_by, status) VALUES (?, ?, ?, ?, ?, 'Saved')",
            (today_iso(), now_iso(), int(count), float(count), current_user()),
        )
        conn.commit()

def save_change_given(amount: float):
    with closing(get_conn()) as conn:
        conn.execute(
            "INSERT INTO change_given_entries (business_date, timestamp, amount, recorded_by, status) VALUES (?, ?, ?, ?, 'Saved')",
            (today_iso(), now_iso(), float(amount), current_user()),
        )
        conn.commit()

def void_entry(table_name: str, entry_id: int, reason: str):
    with closing(get_conn()) as conn:
        conn.execute(
            f"UPDATE {table_name} SET status='Void', voided_by=?, voided_timestamp=?, void_reason=? WHERE id=?",
            (current_user(), now_iso(), reason, entry_id),
        )
        conn.commit()

def render_login():
    st.title(t("app_title"))
    c1, c2 = st.columns(2)
    if c1.button(TEXT["en"]["login_english"], use_container_width=True):
        st.session_state.lang = "en"
    if c2.button(TEXT["es"]["login_spanish"], use_container_width=True):
        st.session_state.lang = "es"

    with st.form("login_form"):
        username = st.text_input(t("username"))
        password = st.text_input(t("password"), type="password")
        submitted = st.form_submit_button(t("sign_in"), use_container_width=True)
        if submitted:
            with closing(get_conn()) as conn:
                row = conn.execute("SELECT * FROM users WHERE username = ? AND active = 1", (username,)).fetchone()
            if row and row["password_hash"] == hash_password(password):
                st.session_state.authenticated = True
                st.session_state.user = row["username"]
                st.session_state.role = row["role"]
                go("main_menu")
            st.error("Invalid login")
    st.button(t("biometric"), disabled=True, use_container_width=True)
    st.caption(t("face_id_note"))

def render_main_menu():
    page_chrome(t("main_menu"))
    totals = summary_totals(today_iso())
    c1, c2, c3 = st.columns(3)
    c1.metric(t("product_sales"), f"${totals['product_sales']:.2f}")
    c2.metric(t("customer_count"), totals["customer_count"])
    c3.metric(t("change_given"), f"${totals['change_given']:.2f}")
    buttons = [
        ("sales_home", t("sales")),
        ("customer_count", t("customer_count")),
        ("change_given", t("change_given")),
        ("bathroom", t("bathroom")),
        ("close_day", t("close_day")),
        ("daily_overview", t("daily_overview")),
        ("purchases_refunds", t("purchases_refunds")),
    ]
    if current_role() == "admin":
        buttons.append(("inventory_received", t("inventory_received")))
    for i in range(0, len(buttons), 2):
        cols = st.columns(2)
        for j, (page, label) in enumerate(buttons[i:i+2]):
            if cols[j].button(label, use_container_width=True):
                go(page)

def render_sales_home():
    require_role("admin", "editor")
    page_chrome(t("sales_home"))
    if msg := st.session_state.pop("flash_message", None):
        st.success(msg)
    if st.button(t("product"), use_container_width=True):
        st.session_state.cart = {}
        go("product_entry")

def render_product_entry():
    require_role("admin", "editor")
    guard_open_day()
    page_chrome(t("product"))
    category_map = {"Product": t("product"), "Beverage": t("beverages"), "Other": t("other")}
    cat = st.segmented_control("Category", ["Product", "Beverage", "Other"], format_func=lambda x: category_map[x], default=st.session_state.get("product_category", "Product"))
    st.session_state.product_category = cat
    cart = st.session_state.setdefault("cart", {})
    products = [row for row in fetch_products() if row["category"] == cat]
    for product in products:
        pid = product["product_id"]
        qty = int(cart.get(pid, 0))
        cols = st.columns([4, 1.2, 1.1, 1.1, 1.1])
        cols[0].write(f"**{product['product_name']}**")
        cols[1].write(f"${float(product['unit_sale_price']):.2f}")
        if cols[2].button("-", key=f"minus_{pid}"):
            cart[pid] = max(0, qty - 1)
            st.rerun()
        cols[3].number_input("qty", min_value=0, value=qty, step=1, key=f"qty_{pid}", label_visibility="collapsed", disabled=True)
        if cols[4].button("+", key=f"plus_{pid}"):
            cart[pid] = qty + 1
            st.rerun()
    if st.button(t("done"), use_container_width=True):
        if not any(v > 0 for v in cart.values()):
            st.warning(t("no_items_selected"))
        else:
            go("sale_summary")

def render_sale_summary():
    require_role("admin", "editor")
    page_chrome(t("sale_summary"))
    cart = st.session_state.get("cart", {})
    products = {row["product_id"]: row for row in fetch_products(False)}
    rows = []
    total = 0.0
    for pid, qty in cart.items():
        if qty > 0 and pid in products:
            p = products[pid]
            line_total = qty * float(p["unit_sale_price"])
            rows.append({
                t("product"): p["product_name"],
                t("qty"): qty,
                t("unit_price"): round(float(p["unit_sale_price"]), 2),
                t("line_total"): round(line_total, 2),
            })
            total += line_total
    if rows:
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    st.subheader(f"{t('total_to_collect')}: ${total:.2f}")

    c1, c2, c3 = st.columns(3)
    if c1.button(t("confirm_save_sale"), use_container_width=True):
        txid = str(uuid.uuid4())
        ts = now_iso()
        with closing(get_conn()) as conn:
            for pid, qty in cart.items():
                if qty > 0 and pid in products:
                    p = products[pid]
                    line_total = qty * float(p["unit_sale_price"])
                    conn.execute("""
                        INSERT INTO sales_lines
                        (transaction_id, business_date, timestamp, product_id, product_name, unit_price, qty, line_total, entered_by, status)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'Saved')
                    """, (txid, today_iso(), ts, pid, p["product_name"], float(p["unit_sale_price"]), int(qty), float(line_total), current_user()))
                    conn.execute("UPDATE products SET inventory_units = COALESCE(inventory_units,0) - ? WHERE product_id = ?", (int(qty), pid))
            conn.commit()
        st.session_state.cart = {}
        st.session_state.flash_message = f"{t('sale_saved')} | {t('total_collected')}: ${total:.2f}"
        go("sales_home")
    if c2.button(t("back_to_edit"), use_container_width=True):
        go("product_entry")
    if c3.button(t("cancel_sale"), use_container_width=True):
        st.session_state.cart = {}
        go("sales_home")

def render_simple_counter(page_key: str, label: str, save_fn, step=1.0, currency=False):
    require_role("admin", "editor")
    guard_open_day()
    page_chrome(label)
    state_key = f"counter_{page_key}"
    current = float(st.session_state.get(state_key, 0))
    cols = st.columns([1,2,1])
    if cols[0].button("-", use_container_width=True, key=f"minus_{page_key}"):
        st.session_state[state_key] = max(0, current - step)
        st.rerun()
    display = f"${current:.2f}" if currency else f"{int(current)}"
    cols[1].text_input("value", value=display, disabled=True, label_visibility="collapsed")
    if cols[2].button("+", use_container_width=True, key=f"plus_{page_key}"):
        st.session_state[state_key] = current + step
        st.rerun()
    if st.button(t("save"), use_container_width=True):
        val = st.session_state.get(state_key, 0)
        if val <= 0:
            st.warning(t("enter_value"))
        else:
            save_fn(val)
            st.session_state[state_key] = 0
            st.session_state.flash_message = {
                "customer": t("customer_count_saved"),
                "bathroom": t("bathroom_saved"),
                "change": t("change_saved"),
            }.get(page_key, t("save"))
            go("main_menu")

def get_today_detail_df():
    with closing(get_conn()) as conn:
        sales = pd.read_sql_query("""
            SELECT business_date, timestamp, product_name as item, qty, line_total as amount, entered_by as recorded_by, status
            FROM sales_lines WHERE business_date = ?
            ORDER BY timestamp DESC, id DESC
        """, conn, params=[today_iso()])
        cust = pd.read_sql_query("""
            SELECT business_date, timestamp, 'Customer Count' as item, count_added as qty, NULL as amount, recorded_by, status
            FROM customer_count_entries WHERE business_date = ?
            ORDER BY timestamp DESC, id DESC
        """, conn, params=[today_iso()])
        bath = pd.read_sql_query("""
            SELECT business_date, timestamp, 'Bathroom' as item, bathroom_count as qty, sales_amount as amount, recorded_by, status
            FROM bathroom_entries WHERE business_date = ?
            ORDER BY timestamp DESC, id DESC
        """, conn, params=[today_iso()])
        change = pd.read_sql_query("""
            SELECT business_date, timestamp, 'Change Given' as item, NULL as qty, amount, recorded_by, status
            FROM change_given_entries WHERE business_date = ?
            ORDER BY timestamp DESC, id DESC
        """, conn, params=[today_iso()])
    frames = []
    for df in [sales, cust, bath, change]:
        if not df.empty:
            frames.append(df)
    if not frames:
        return pd.DataFrame(columns=["business_date","timestamp","item","qty","amount","recorded_by","status"])
    return pd.concat(frames, ignore_index=True).sort_values("timestamp", ascending=False)

def daily_summary_table():
    with closing(get_conn()) as conn:
        df = pd.read_sql_query("""
        WITH all_dates AS (
            SELECT business_date d FROM sales_lines
            UNION SELECT business_date FROM bathroom_entries
            UNION SELECT business_date FROM customer_count_entries
            UNION SELECT business_date FROM change_given_entries
            UNION SELECT business_date FROM day_close
        )
        SELECT a.d as date,
               CASE strftime('%w', a.d)
                 WHEN '0' THEN 'Sunday'
                 WHEN '1' THEN 'Monday'
                 WHEN '2' THEN 'Tuesday'
                 WHEN '3' THEN 'Wednesday'
                 WHEN '4' THEN 'Thursday'
                 WHEN '5' THEN 'Friday'
                 WHEN '6' THEN 'Saturday'
               END as day_of_week,
               COALESCE((SELECT SUM(line_total) FROM sales_lines s WHERE s.business_date = a.d AND s.status != 'Void'),0) as product_sales,
               COALESCE((SELECT SUM(qty) FROM sales_lines s WHERE s.business_date = a.d AND s.status != 'Void'),0) as products_sold_count,
               COALESCE((SELECT SUM(sales_amount) FROM bathroom_entries b WHERE b.business_date = a.d AND b.status != 'Void'),0) as bathroom,
               COALESCE((SELECT SUM(line_total) FROM sales_lines s WHERE s.business_date = a.d AND s.status != 'Void'),0) +
               COALESCE((SELECT SUM(sales_amount) FROM bathroom_entries b WHERE b.business_date = a.d AND b.status != 'Void'),0) as total_sales,
               COALESCE((SELECT SUM(count_added) FROM customer_count_entries c WHERE c.business_date = a.d AND c.status != 'Void'),0) as customer_count,
               COALESCE((SELECT SUM(amount) FROM change_given_entries g WHERE g.business_date = a.d AND g.status != 'Void'),0) as change_given
        FROM all_dates a
        ORDER BY a.d DESC
        """, conn)
    return df

def render_daily_overview():
    page_chrome(t("daily_overview"))
    ds = daily_summary_table()
    if not ds.empty:
        show = ds.rename(columns={
            "date": t("date"),
            "day_of_week": t("day_of_week"),
            "product_sales": t("product_sales"),
            "products_sold_count": t("products_sold_count"),
            "bathroom": t("bathroom"),
            "total_sales": t("total_sales"),
            "customer_count": t("customer_count"),
            "change_given": t("change_given"),
        })
        st.dataframe(show, use_container_width=True, hide_index=True)
    else:
        st.info("No activity yet.")

    st.subheader("Today's activity")
    detail = get_today_detail_df()
    if not detail.empty:
        detail["timestamp"] = detail["timestamp"].apply(fmt_ts)
        st.dataframe(detail.rename(columns={"timestamp": t("timestamp"), "item": t("product"), "qty": t("qty"), "amount": t("amount"), "recorded_by": t("recorded_by"), "status": t("status")}), use_container_width=True, hide_index=True)
    render_void_tools()

def render_void_tools():
    if current_role() not in ["admin", "editor"] or is_day_closed(today_iso()):
        return
    with st.expander("Void entries on open days"):
        entry_type = st.selectbox("Entry type", list(VOIDABLE.keys()))
        table_name, label_column, extra_column = VOIDABLE[entry_type]
        with closing(get_conn()) as conn:
            sql = f"SELECT id, timestamp, {label_column} as label"
            if extra_column:
                sql += f", {extra_column} as extra"
            sql += f" FROM {table_name} WHERE business_date = ? AND status = 'Saved' ORDER BY id DESC LIMIT 50"
            rows = conn.execute(sql, (today_iso(),)).fetchall()
        if not rows:
            st.info("No saved entries available.")
            return
        option_map = {}
        for row in rows:
            label = f"{row['id']} | {fmt_time_only(row['timestamp'])} | {row['label']}"
            if extra_column:
                label += f" | {row['extra']}"
            option_map[label] = row["id"]
        selected = st.selectbox("Select entry", list(option_map.keys()))
        reason = st.text_input(t("void_reason"))
        if st.button(t("void"), use_container_width=True):
            void_entry(table_name, option_map[selected], reason)
            st.success(t("entry_voided"))
            st.rerun()

def render_purchases_refunds():
    require_role("admin", "editor")
    guard_open_day()
    page_chrome(t("purchases_refunds"))
    entry_type = st.selectbox(t("type"), [t("purchase"), t("refund")])

    if entry_type == t("purchase"):
        with st.form("purchase_form"):
            category = st.selectbox(t("category"), PURCHASE_CATEGORIES)
            amount = st.number_input(t("amount"), min_value=0.0, format="%.2f")
            description = st.text_input(t("description")) if category == "Other" else st.text_input(t("description"))
            save = st.form_submit_button(t("save"), use_container_width=True)
            if save:
                st.session_state.pending_purchase = {"category": category, "amount": amount, "description": description}
                go("purchase_receipt_prompt")
    else:
        with st.form("refund_form"):
            machine_number = st.number_input(t("machine_number"), min_value=0, step=1)
            customer_name = st.text_input(t("customer_name"))
            customer_phone = st.text_input(t("customer_phone"))
            issue_code = st.text_input(t("issue_code"))
            amount_refunded = st.number_input(t("amount_refunded"), min_value=0.0, format="%.2f")
            issue_description = st.selectbox(t("issue_description"), REFUND_ISSUES)
            comment = st.text_area(t("comment"))
            submitted = st.form_submit_button(t("save"), use_container_width=True)
            if submitted:
                with closing(get_conn()) as conn:
                    conn.execute("""
                        INSERT INTO purchase_refund_entries
                        (business_date, timestamp, entry_type, machine_number, customer_name, customer_phone, issue_code, amount, issue_description, comment, recorded_by, status)
                        VALUES (?, ?, 'Refund', ?, ?, ?, ?, ?, ?, ?, ?, 'Saved')
                    """, (today_iso(), now_iso(), int(machine_number), customer_name, customer_phone, issue_code, amount_refunded, issue_description, comment, current_user()))
                    conn.commit()
                st.session_state.flash_message = t("refund_saved")
                go("main_menu")

def render_purchase_receipt_prompt():
    require_role("admin", "editor")
    guard_open_day()
    page_chrome(t("add_receipt"))
    cols = st.columns(2)
    if cols[0].button(t("yes"), use_container_width=True):
        go("purchase_receipt_upload")
    if cols[1].button(t("no"), use_container_width=True):
        data = st.session_state.pop("pending_purchase", None)
        if data:
            with closing(get_conn()) as conn:
                conn.execute("""
                    INSERT INTO purchase_refund_entries
                    (business_date, timestamp, entry_type, category, amount, description, recorded_by, status)
                    VALUES (?, ?, 'Purchase', ?, ?, ?, ?, 'Saved')
                """, (today_iso(), now_iso(), data["category"], data["amount"], data["description"], current_user()))
                conn.commit()
        st.session_state.flash_message = t("purchase_saved")
        go("main_menu")

def render_purchase_receipt_upload():
    require_role("admin", "editor")
    guard_open_day()
    page_chrome(t("add_receipt"))
    photo = st.camera_input("Receipt photo")
    if st.button(t("save"), use_container_width=True):
        data = st.session_state.pop("pending_purchase", None)
        if data:
            photo_name = photo.name if photo else None
            photo_bytes = photo.getvalue() if photo else None
            with closing(get_conn()) as conn:
                conn.execute("""
                    INSERT INTO purchase_refund_entries
                    (business_date, timestamp, entry_type, category, amount, description, receipt_image_name, receipt_image_bytes, recorded_by, status)
                    VALUES (?, ?, 'Purchase', ?, ?, ?, ?, ?, ?, 'Saved')
                """, (today_iso(), now_iso(), data["category"], data["amount"], data["description"], photo_name, photo_bytes, current_user()))
                conn.commit()
        st.session_state.flash_message = t("purchase_saved")
        go("main_menu")

def render_inventory_received():
    require_role("admin")
    guard_open_day()
    page_chrome(t("inventory_received"))
    case_cart = st.session_state.setdefault("inventory_cases", {})
    for product in fetch_products():
        pid = product["product_id"]
        qty = int(case_cart.get(pid, 0))
        cols = st.columns([4, 1.2, 1.1, 1.1, 1.1])
        cols[0].write(f"**{product['product_name']}**")
        cols[1].write(f"{t('units_per_case')}: {int(product['units_per_case'] or 0)}")
        if cols[2].button("-", key=f"im_{pid}"):
            case_cart[pid] = max(0, qty - 1)
            st.rerun()
        cols[3].number_input("cases", min_value=0, value=qty, step=1, key=f"cases_{pid}", label_visibility="collapsed", disabled=True)
        if cols[4].button("+", key=f"ip_{pid}"):
            case_cart[pid] = qty + 1
            st.rerun()
    if st.button(t("done"), use_container_width=True):
        go("inventory_received_summary")

def render_inventory_received_summary():
    require_role("admin")
    page_chrome(t("inventory_received"))
    products = {row["product_id"]: row for row in fetch_products(False)}
    selected = []
    total_units = 0
    for pid, cases in st.session_state.get("inventory_cases", {}).items():
        if cases > 0 and pid in products:
            p = products[pid]
            upc = int(p["units_per_case"] or 0)
            added = int(cases) * upc
            total_units += added
            selected.append((p, int(cases), upc, added))
    if not selected:
        st.info("No cases selected.")
        return
    df = pd.DataFrame([{
        t("product"): p["product_name"],
        t("cases_received"): cases,
        t("units_per_case"): upc,
        "Units Added": added
    } for p, cases, upc, added in selected])
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.write(f"Total Units Added: {total_units}")

    c1, c2, c3 = st.columns(3)
    if c1.button(t("confirm_save_sale"), use_container_width=True):
        rid = str(uuid.uuid4())
        ts = now_iso()
        with closing(get_conn()) as conn:
            for p, cases, upc, added in selected:
                conn.execute("""
                    INSERT INTO inventory_receipts
                    (receipt_id, business_date, timestamp, product_id, product_name, units_per_case, cases_received, units_added, recorded_by, status)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'Saved')
                """, (rid, today_iso(), ts, p["product_id"], p["product_name"], upc, cases, added, current_user()))
                conn.execute("UPDATE products SET inventory_units = COALESCE(inventory_units,0) + ? WHERE product_id = ?", (added, p["product_id"]))
            conn.commit()
        st.session_state.inventory_cases = {}
        st.session_state.flash_message = t("inventory_saved")
        go("main_menu")
    if c2.button(t("back_to_edit"), use_container_width=True):
        go("inventory_received")
    if c3.button(t("cancel"), use_container_width=True):
        st.session_state.inventory_cases = {}
        go("main_menu")

def render_close_day():
    require_role("admin", "editor")
    page_chrome(t("close_day"))
    day = today_iso()
    totals = summary_totals(day)

    st.subheader(t("summary"))
    c1, c2, c3 = st.columns(3)
    c1.metric(t("product_sales"), f"${totals['product_sales']:.2f}")
    c2.metric(t("bathroom_sales"), f"${totals['bathroom_sales']:.2f}")
    c3.metric(t("total_sales"), f"${totals['total_sales']:.2f}")
    c4, c5, c6 = st.columns(3)
    c4.metric(t("products_sold_count"), totals["products_sold_count"])
    c5.metric(t("customer_count"), totals["customer_count"])
    c6.metric(t("change_given"), f"${totals['change_given']:.2f}")
    c7, c8 = st.columns(2)
    c7.metric(t("purchases"), f"${totals['purchases']:.2f}")
    c8.metric(t("refunds"), f"${totals['refunds']:.2f}")

    default_cash = get_carry_forward_starting_cash(day)
    with st.form("close_day_form"):
        starting_cash = st.number_input(t("starting_cash"), min_value=0.0, value=float(default_cash), format="%.2f")
        money_on_hand = st.number_input(t("money_on_hand"), min_value=0.0, value=0.0, format="%.2f")

        st.markdown(f"### {t('cash_coin_adjustments')}")
        adjustment_inputs = []
        for idx in range(3):
            a, b = st.columns([2, 1])
            adjustment_type = a.selectbox(f"{t('type')} {idx+1}", [""] + ADJUSTMENT_TYPES, key=f"adj_type_{idx}")
            amount = b.number_input(f"{t('amount')} {idx+1}", min_value=0.0, value=0.0, format="%.2f", key=f"adj_amt_{idx}")
            note = st.text_input(f"Note {idx+1}", key=f"adj_note_{idx}")
            adjustment_inputs.append((adjustment_type, amount, note))

        notes = st.text_area(t("notes"))
        expected = starting_cash + totals["total_sales"] - totals["refunds"] - totals["change_given"] - totals["purchases"] + totals["net_adjustments"]
        st.caption(f"{t('expected_money_on_hand')}: ${expected:.2f}")
        submit = st.form_submit_button(t("confirm_close_day"), use_container_width=True)
        if submit:
            net_new_adjustments = 0.0
            with closing(get_conn()) as conn:
                for adjustment_type, amount, note in adjustment_inputs:
                    if adjustment_type and amount > 0:
                        conn.execute("""
                            INSERT INTO cash_adjustments (business_date, timestamp, adjustment_type, amount, note, recorded_by, status)
                            VALUES (?, ?, ?, ?, ?, ?, 'Saved')
                        """, (day, now_iso(), adjustment_type, amount, note, current_user()))
                        if adjustment_type in ("Cash Added", "Coin Added"):
                            net_new_adjustments += amount
                        elif adjustment_type in ("Cash Taken", "Coin Taken"):
                            net_new_adjustments -= amount
                conn.commit()
            totals = summary_totals(day)
            expected = starting_cash + totals["total_sales"] - totals["refunds"] - totals["change_given"] - totals["purchases"] + totals["net_adjustments"]
            over_short = money_on_hand - expected
            with closing(get_conn()) as conn:
                conn.execute("""
                    INSERT INTO day_close
                    (business_date, closed_timestamp, closed_by, product_sales, products_sold_count, bathroom_sales, total_sales,
                     customer_count, change_given, purchases, refunds, starting_cash, money_on_hand, expected_money_on_hand,
                     over_short, notes, status)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Closed')
                    ON CONFLICT(business_date) DO UPDATE SET
                        closed_timestamp=excluded.closed_timestamp,
                        closed_by=excluded.closed_by,
                        product_sales=excluded.product_sales,
                        products_sold_count=excluded.products_sold_count,
                        bathroom_sales=excluded.bathroom_sales,
                        total_sales=excluded.total_sales,
                        customer_count=excluded.customer_count,
                        change_given=excluded.change_given,
                        purchases=excluded.purchases,
                        refunds=excluded.refunds,
                        starting_cash=excluded.starting_cash,
                        money_on_hand=excluded.money_on_hand,
                        expected_money_on_hand=excluded.expected_money_on_hand,
                        over_short=excluded.over_short,
                        notes=excluded.notes,
                        status='Closed'
                """, (day, now_iso(), current_user(), totals["product_sales"], totals["products_sold_count"], totals["bathroom_sales"], totals["total_sales"], totals["customer_count"], totals["change_given"], totals["purchases"], totals["refunds"], starting_cash, money_on_hand, expected, over_short, notes))
                conn.commit()
            st.success(t("closeout_saved"))
            st.info(t("close_day_warning"))
            st.rerun()

    if is_day_closed(day):
        st.divider()
        st.subheader(t("reopen_day"))
        with st.form("reopen_form"):
            reason = st.text_area(t("reopen_reason"))
            submit = st.form_submit_button(t("reopen_day"), use_container_width=True)
            if submit:
                with closing(get_conn()) as conn:
                    conn.execute("UPDATE day_close SET status='Open' WHERE business_date = ?", (day,))
                    conn.execute("INSERT INTO day_reopen_log (business_date, reopened_timestamp, reopened_by, reason) VALUES (?, ?, ?, ?)", (day, now_iso(), current_user(), reason))
                    conn.commit()
                st.success(t("day_reopened"))
                st.info(t("close_day_warning"))
                st.rerun()

def render_reports():
    require_role("admin", "viewer")
    page_chrome(t("reports"))
    st.subheader(t("cumulative_activity"))
    ds = daily_summary_table()
    if not ds.empty:
        st.dataframe(ds, use_container_width=True, hide_index=True)
        st.download_button(
            t("export_excel"),
            data=to_excel_bytes(ds),
            file_name="ez_coin_laundry_cumulative_activity.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )
    else:
        st.info("No data yet.")
    with closing(get_conn()) as conn:
        sales = pd.read_sql_query("SELECT * FROM sales_lines ORDER BY timestamp DESC", conn)
        closeouts = pd.read_sql_query("SELECT * FROM day_close ORDER BY business_date DESC", conn)
        inventory = pd.read_sql_query("SELECT * FROM products ORDER BY display_order, product_name", conn)
    st.subheader("Products")
    st.dataframe(inventory, use_container_width=True, hide_index=True)
    st.subheader("Sales")
    st.dataframe(sales, use_container_width=True, hide_index=True)
    st.subheader("Closeouts")
    st.dataframe(closeouts, use_container_width=True, hide_index=True)

def to_excel_bytes(df: pd.DataFrame) -> bytes:
    from io import BytesIO
    bio = BytesIO()
    with pd.ExcelWriter(bio, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Cumulative Activity")
    bio.seek(0)
    return bio.read()

def render_admin():
    require_role("admin")
    page_chrome(t("admin"))
    tab1, tab2, tab3 = st.tabs([t("products"), t("users"), t("settings")])

    with tab1:
        st.subheader(t("products"))
        products = pd.DataFrame([dict(r) for r in fetch_products(False)])
        if not products.empty:
            st.dataframe(products, use_container_width=True, hide_index=True)
        with st.expander(t("add_product"), expanded=False):
            with st.form("add_product_form"):
                product_id = st.text_input("Product ID", value=f"P{uuid.uuid4().hex[:4].upper()}")
                product_name = st.text_input("Product Name")
                category = st.selectbox(t("category"), ["Product", "Beverage", "Other"])
                price = st.number_input(t("unit_price"), min_value=0.0, format="%.2f")
                units_per_case = st.number_input(t("units_per_case"), min_value=0, step=1)
                inventory_units = st.number_input(t("inventory_units"), min_value=0, step=1)
                display_order = st.number_input(t("display_order"), min_value=1, step=1, value=999)
                active = st.checkbox(t("active"), value=True)
                if st.form_submit_button(t("add_product"), use_container_width=True):
                    with closing(get_conn()) as conn:
                        conn.execute("""
                            INSERT INTO products (product_id, product_name, category, unit_sale_price, units_per_case, inventory_units, active, display_order)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                        """, (product_id, product_name, category, price, units_per_case, inventory_units, int(active), display_order))
                        conn.commit()
                    st.success("Product added.")
                    st.rerun()

        with st.expander(t("edit_product"), expanded=False):
            rows = fetch_products(False)
            options = {f"{r['product_name']} ({r['product_id']})": r for r in rows}
            if options:
                selected = st.selectbox("Select Product", list(options.keys()))
                row = options[selected]
                with st.form("edit_product_form"):
                    product_name = st.text_input("Product Name", value=row["product_name"])
                    category = st.selectbox(t("category"), ["Product", "Beverage", "Other"], index=["Product","Beverage","Other"].index(row["category"]))
                    price = st.number_input(t("unit_price"), min_value=0.0, value=float(row["unit_sale_price"]), format="%.2f")
                    units_per_case = st.number_input(t("units_per_case"), min_value=0, value=int(row["units_per_case"] or 0), step=1)
                    inventory_units = st.number_input(t("inventory_units"), min_value=0, value=int(row["inventory_units"] or 0), step=1)
                    display_order = st.number_input(t("display_order"), min_value=1, value=int(row["display_order"]), step=1)
                    active = st.checkbox(t("active"), value=bool(row["active"]))
                    if st.form_submit_button(t("save"), use_container_width=True):
                        with closing(get_conn()) as conn:
                            conn.execute("""
                                UPDATE products
                                SET product_name=?, category=?, unit_sale_price=?, units_per_case=?, inventory_units=?, active=?, display_order=?
                                WHERE product_id=?
                            """, (product_name, category, price, units_per_case, inventory_units, int(active), display_order, row["product_id"]))
                            conn.commit()
                        st.success("Product updated.")
                        st.rerun()

    with tab2:
        st.subheader(t("users"))
        with closing(get_conn()) as conn:
            users = conn.execute("SELECT id, username, role, active, biometric_enabled FROM users ORDER BY username").fetchall()
        udf = pd.DataFrame([dict(u) for u in users])
        if not udf.empty:
            st.dataframe(udf, use_container_width=True, hide_index=True)
        with st.expander(t("add_user"), expanded=False):
            with st.form("add_user_form"):
                username = st.text_input("Username")
                password = st.text_input("Password")
                role = st.selectbox(t("role"), ["admin", "editor", "viewer"])
                active = st.checkbox(t("active"), value=True)
                biometric = st.checkbox("Biometric enabled", value=False)
                if st.form_submit_button(t("add_user"), use_container_width=True):
                    with closing(get_conn()) as conn:
                        conn.execute(
                            "INSERT INTO users (username, password_hash, role, active, biometric_enabled) VALUES (?, ?, ?, ?, ?)",
                            (username, hash_password(password), role, int(active), int(biometric)),
                        )
                        conn.commit()
                    st.success("User added.")
                    st.rerun()
        with st.expander(t("edit_user"), expanded=False):
            opts = {u["username"]: u for u in users}
            if opts:
                selected = st.selectbox("Select User", list(opts.keys()))
                row = opts[selected]
                with st.form("edit_user_form"):
                    role = st.selectbox(t("role"), ["admin", "editor", "viewer"], index=["admin","editor","viewer"].index(row["role"]))
                    active = st.checkbox(t("active"), value=bool(row["active"]))
                    biometric = st.checkbox("Biometric enabled", value=bool(row["biometric_enabled"]))
                    new_password = st.text_input("New Password (optional)")
                    if st.form_submit_button(t("save"), use_container_width=True):
                        with closing(get_conn()) as conn:
                            if new_password.strip():
                                conn.execute("UPDATE users SET role=?, active=?, biometric_enabled=?, password_hash=? WHERE id=?",
                                             (role, int(active), int(biometric), hash_password(new_password), row["id"]))
                            else:
                                conn.execute("UPDATE users SET role=?, active=?, biometric_enabled=? WHERE id=?",
                                             (role, int(active), int(biometric), row["id"]))
                            conn.commit()
                        st.success("User updated.")
                        st.rerun()

    with tab3:
        st.subheader(t("settings"))
        with st.form("settings_form"):
            starting_cash_default = st.number_input("Starting Cash Default", min_value=0.0, value=float(get_setting("starting_cash_default", "0")), format="%.2f")
            rolled_coin_reserve = st.number_input(t("starting_rolled_coin_reserve"), min_value=0.0, value=float(get_setting("starting_rolled_coin_reserve", "0")), format="%.2f")
            if st.form_submit_button(t("save"), use_container_width=True):
                set_setting("starting_cash_default", str(starting_cash_default))
                set_setting("starting_rolled_coin_reserve", str(rolled_coin_reserve))
                st.success("Settings saved.")
        st.subheader(t("cumulative_activity"))
        ds = daily_summary_table()
        if not ds.empty:
            st.dataframe(ds, use_container_width=True, hide_index=True)
            st.download_button(
                t("export_excel"),
                data=to_excel_bytes(ds),
                file_name="ez_coin_laundry_cumulative_activity.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )

def main():
    st.set_page_config(page_title="EZ Coin Laundry", page_icon="🧺", layout="wide")
    init_db()
    st.session_state.setdefault("lang", "en")
    st.session_state.setdefault("page", "login")
    st.session_state.setdefault("authenticated", False)

    if not st.session_state.get("authenticated"):
        render_login()
        return

    page = st.session_state.get("page", "main_menu")
    pages = {
        "main_menu": render_main_menu,
        "sales_home": render_sales_home,
        "product_entry": render_product_entry,
        "sale_summary": render_sale_summary,
        "customer_count": lambda: render_simple_counter("customer", t("customer_count"), save_customer_count, step=1, currency=False),
        "bathroom": lambda: render_simple_counter("bathroom", t("bathroom"), save_bathroom, step=1, currency=False),
        "change_given": lambda: render_simple_counter("change", t("change_given"), save_change_given, step=1.0, currency=True),
        "daily_overview": render_daily_overview,
        "purchases_refunds": render_purchases_refunds,
        "purchase_receipt_prompt": render_purchase_receipt_prompt,
        "purchase_receipt_upload": render_purchase_receipt_upload,
        "inventory_received": render_inventory_received,
        "inventory_received_summary": render_inventory_received_summary,
        "close_day": render_close_day,
        "reports": render_reports,
        "admin": render_admin,
    }
    pages.get(page, render_main_menu)()

if __name__ == "__main__":
    main()
