import subprocess

def run_nikto(target):
    if not target.startswith("http://") and not target.startswith("https://"):
        target = "http://" + target

    print("\n==============================")
    print("Running Nikto Scan")
    print("==============================")

    result = subprocess.run(
        ["nikto", "-h", target],
        capture_output=True,
        text=True
    )

    print(result.stdout)

    with open("reports/nikto_report.txt", "w") as file:
        file.write(result.stdout)

    print("\nNikto report saved successfully.")

progress["value"] =  100
root.update()

