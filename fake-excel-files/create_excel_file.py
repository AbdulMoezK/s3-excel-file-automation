from datetime import datetime, timedelta
from faker import Faker
from zoneinfo import ZoneInfo
import xlsxwriter

fake = Faker("en_CA")
now = datetime.now(ZoneInfo("America/Toronto"))

filename = fake.bothify(text="fakereport-????-####.xlsx")

workbook = xlsxwriter.Workbook(f"fake-excel-files\{filename}")
worksheet = workbook.add_worksheet("2026")

worksheet_headers = [
    "Transaction ID",
    "Date",
    "Hour",
    "Successful",
    "Failed",
    "Total",
    "Status"
]

worksheet.write_row(0, 0, worksheet_headers)

transactionID = fake.unique.bothify("TXN-########")
date = now.strftime("%Y-%m-%d")
time = now.strftime("%H")
status = fake.random_element(
    elements=["Completed", "Pending", "In Progress"]
)

row_index = 1

for day in range(5, 0, -1):

    date = (now - timedelta(days=day)).strftime("%Y-%m-%d")

    for hour in range(24):

        transactionID = fake.unique.bothify("TXN-########")

        status = fake.random_element(
            elements=["Completed", "Pending", "In Progress"]
        )
        time = f"{hour:02d}:00"
        row_of_data = (
            transactionID,
            date,
            time,
            None,
            None,
            None,
            status
        )

        worksheet.write_row(row_index, 0, row_of_data)

        row_index += 1

workbook.close()