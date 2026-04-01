def analyze_report():
    try:
        with open("reports/report.html", "r") as f:
            data = f.read()

        if "failed" in data.lower():
            print("⚠️ Some tests failed. Check login/cart functionality.")
        else:
            print("✅ All tests passed successfully. Application is stable.")

    except:
        print("Report not found")