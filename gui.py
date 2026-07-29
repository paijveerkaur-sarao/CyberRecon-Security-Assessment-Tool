import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import threading
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

import traceback

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)

import scanner
import whoislookup
from modules import nikto_scan

import combine_reports
import pdf_report


# --------------------------------------------------
# Create folders if they do not exist
# --------------------------------------------------

os.makedirs("reports", exist_ok=True)
os.makedirs("logs", exist_ok=True)


root = tk.Tk()

root.title("CyberRecon v1.0 - Security Assessment Tool")
root.geometry("900x650")
root.configure(bg="#ecf0f1")
root.resizable(False, False)


# --------------------------------------------------
# Title
# --------------------------------------------------

title = tk.Label(
    root,
    text="CyberRecon Security Assessment Tool",
    font=("Arial",22,"bold"),
    bg="#ecf0f1",
    fg="#2c3e50"
)

title.pack(pady=20)


# --------------------------------------------------
# Target Label
# --------------------------------------------------

label = tk.Label(
    root,
    text="Enter Target Domain or IP:",
    font=("Arial",12),
    bg="#ecf0f1",
    fg="#2c3e50"
)

label.pack()


# --------------------------------------------------
# Target Entry
# --------------------------------------------------

target_entry = tk.Entry(
    root,
    width=45,
    font=("Arial", 12)
)

target_entry.pack(pady=10)


# --------------------------------------------------
# Progress Bar
# --------------------------------------------------

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=500,
    mode="determinate",
    maximum=100
)

progress.pack(pady=10)


# --------------------------------------------------
# Status Label
# --------------------------------------------------

status = tk.Label(
    root,
    text="Status : Waiting...",
    fg="#2980b9",
    bg="#ecf0f1",
    font=("Arial",11,"bold")
)

status.pack()


# --------------------------------------------------
# Output Console
# --------------------------------------------------

output = tk.Text(
    root,
    height=18,
    width=100,
    font=("Consolas",10),
    bg="#ffffff",
    fg="#2c3e50",
    relief="solid",
    borderwidth=1
)

output.pack(pady=15)


def log(text):
    output.insert(tk.END, text + "\n")
    output.see(tk.END)


# --------------------------------------------------
# Main Scan Function
# --------------------------------------------------

def run_scan():

    target = target_entry.get().strip()

    if target == "":
        messagebox.showerror(
            "Error",
            "Please enter a Target Domain or IP Address."
        )
        return

    start_button.config(state="disabled")

    progress["value"] = 0
    root.update_idletasks()

    status.config(
        text="Running Scan...",
        fg="blue"
    )

    output.delete(1.0, tk.END)

    try:

        log("=" * 60)
        log("CyberRecon Security Assessment Started")
        log("=" * 60)
        log("")

        # ---------------- Nmap ----------------

        log("[1/3] Running Nmap Scan...")
        scanner.start_scan(target)

        progress["value"] = 35
        root.update_idletasks()

        log("✓ Nmap Scan Completed\n")

        # ---------------- WHOIS ----------------

        log("[2/3] Running WHOIS Lookup...")
        whoislookup.get_whois(target)

        progress["value"] = 65
        root.update_idletasks()

        log("✓ WHOIS Lookup Completed\n")

        # ---------------- Nikto ----------------

        log("[3/3] Running Nikto Scan...")
        nikto_scan.run_nikto(target)

        progress["value"] = 90
        root.update_idletasks()

        log("✓ Nikto Scan Completed\n")

        # ---------------- Reports ----------------

        combine_reports.combine()

        pdf_report.generate_pdf()

        progress["value"] = 100
        root.update_idletasks()

        log("✓ Final Report Generated")
        log("✓ PDF Report Generated")
        log("")
        log("=" * 60)
        log("Security Assessment Completed Successfully")
        log("=" * 60)

        status.config(
            text="Status : Completed Successfully",
            fg="green"
        )

        messagebox.showinfo(
            "Completed",
            "Security Assessment Completed Successfully."
        )

    except Exception as e:

        progress["value"] = 0

        status.config(
            text="Status : Failed",
            fg="red"
        )

        log("")
        log("ERROR:")
        log(str(e))

        messagebox.showerror(
            "Error",
            str(e)
        )

    finally:

        start_button.config(state="normal")


# --------------------------------------------------
# Start Thread
# --------------------------------------------------

def start_scan():

    threading.Thread(
        target=run_scan,
        daemon=True
    ).start()


# --------------------------------------------------
# Open Files
# --------------------------------------------------

def open_report():
    os.system("xdg-open reports/final_report.txt")


def open_pdf():
    os.system("xdg-open reports/CyberRecon_Report.pdf")


def open_logs():
    os.system("xdg-open logs/activity.log")


# --------------------------------------------------
# Buttons Frame
# --------------------------------------------------

button_frame = tk.Frame(
    root,
    bg="#ecf0f1"
)

button_frame.pack(pady=15)

# --------------------------------------------------
# Buttons
# --------------------------------------------------

start_button = tk.Button(
    button_frame,
    text="Start Scan",
    command=start_scan,
    bg="#2ecc71",
    fg="white",
    width=15,
    font=("Arial", 10, "bold")
)
start_button.grid(row=0, column=0, padx=10)

report_button = tk.Button(
    button_frame,
    text="Open Final Report",
    command=open_report,
    bg="#3498db",
    fg="white",
    width=18,
    font=("Arial", 10, "bold")
)
report_button.grid(row=0, column=1, padx=10)

pdf_button = tk.Button(
    button_frame,
    text="Open PDF",
    command=open_pdf,
    bg="#9b59b6",
    fg="white",
    width=15,
    font=("Arial", 10, "bold")
)
pdf_button.grid(row=0, column=2, padx=10)

logs_button = tk.Button(
    button_frame,
    text="Open Logs",
    command=open_logs,
    bg="#f39c12",
    fg="white",
    width=15,
    font=("Arial", 10, "bold")
)
logs_button.grid(row=0, column=3, padx=10)

exit_button = tk.Button(
    button_frame,
    text="Exit",
    command=root.destroy,
    bg="#e74c3c",
    fg="white",
    width=10,
    font=("Arial", 10, "bold")
)
exit_button.grid(row=0, column=4, padx=10)


# --------------------------------------------------
# Footer
# --------------------------------------------------

footer = tk.Label(
    root,
    text="Powered by Python • Nmap • WHOIS • Nikto",
    bg="#ecf0f1",
    fg="#7f8c8d",
    font=("Arial",10)
)

footer.pack(side="bottom", pady=15)


# --------------------------------------------------
# Start GUI
# --------------------------------------------------

root.mainloop()
