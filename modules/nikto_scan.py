import subprocess
from datetime import datetime


def run_nikto(target):

    print("\n" + "=" * 60)
    print("Running Nikto Scan")
    print("=" * 60)

    if not target.startswith("http://") and not target.startswith("https://"):
        target = "http://" + target

    current = datetime.now()

    print("\nExecuting Command:")
    print(["nikto", "-h", target, "-maxtime", "30s"])

    try:

        result = subprocess.run(
            [
                "nikto",
                "-h",
                target,
                "-maxtime",
                "30s"
            ],
            capture_output=True,
            text=True
        )

        print(result.stdout)

        if result.stderr:
            print(result.stderr)

        with open("reports/nikto_report.txt", "w") as file:

            file.write("=" * 60 + "\n")
            file.write("CyberRecon Security Assessment Report\n")
            file.write("=" * 60 + "\n\n")

            file.write(f"Date : {current.strftime('%d-%m-%Y')}\n")
            file.write(f"Time : {current.strftime('%H:%M:%S')}\n")
            file.write(f"Target : {target}\n\n")

            file.write("=" * 60 + "\n")
            file.write("NIKTO REPORT\n")
            file.write("=" * 60 + "\n\n")

            file.write(result.stdout)

            if result.stderr:
                file.write("\n")
                file.write(result.stderr)

        print("\nNikto report saved successfully.")

    except Exception as e:

        print("\nNikto Scan Failed")
        print(e)

        with open("reports/nikto_report.txt", "w") as file:

            file.write("=" * 60 + "\n")
            file.write("CyberRecon Security Assessment Report\n")
            file.write("=" * 60 + "\n\n")

            file.write(f"Date : {current.strftime('%d-%m-%Y')}\n")
            file.write(f"Time : {current.strftime('%H:%M:%S')}\n")
            file.write(f"Target : {target}\n\n")

            file.write("=" * 60 + "\n")
            file.write("NIKTO FAILED\n")
            file.write("=" * 60 + "\n\n")

            file.write(str(e))
