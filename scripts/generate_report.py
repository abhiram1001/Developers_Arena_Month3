from src.reporter import (
    generate_temperature_report,
    generate_rainfall_report,
    generate_system_summary
)

if __name__ == "__main__":
    generate_temperature_report()
    generate_rainfall_report()
    generate_system_summary()

    print("Reports generated successfully.")