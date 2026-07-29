import subprocess
from datetime import datetime


def start_scan(target):

    print("\n" + "=" * 60)
    print("Running Nmap Scan")
    print("=" * 60)

    current = datetime.now()

    try:

        result = subprocess.run(
            [
                "nmap",
                "-F",
                "-sV",
                target
            ],
            capture_output=True,
            text=True
        )

        print(result.stdout)

        with open("reports/nmap_report.txt", "w") as file:

            file.write("=" * 60 + "\n")
            file.write("CyberRecon Security Assessment Report\n")
            file.write("=" * 60 + "\n\n")

            file.write(f"Date : {current.strftime('%d-%m-%Y')}\n")
            file.write(f"Time : {current.strftime('%H:%M:%S')}\n")
            file.write(f"Target : {target}\n\n")

            file.write("=" * 60 + "\n")
            file.write("NMAP REPORT\n")
            file.write("=" * 60 + "\n\n")

            file.write(result.stdout)

            if result.stderr:
                file.write("\n")
                file.write(result.stderr)

        print("\nNmap report saved successfully.")

    except Exception as e:

        print("\nNmap Scan Failed")
        print(e)

        with open("reports/nmap_report.txt", "w") as file:

            file.write("=" * 60 + "\n")
            file.write("CyberRecon Security Assessment Report\n")
            file.write("=" * 60 + "\n\n")

            file.write(f"Date : {current.strftime('%d-%m-%Y')}\n")
            file.write(f"Time : {current.strftime('%H:%M:%S')}\n")
            file.write(f"Target : {target}\n\n")

            file.write("=" * 60 + "\n")
            file.write("NMAP FAILED\n")
            file.write("=" * 60 + "\n\n")

            file.write(str(e))
