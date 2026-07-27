import traceback

from fastapi import UploadFile, HTTPException
import csv
import io
from datetime import date,datetime
from schemas.DistributorMaster import DistributorMaster
from utils.distributor_header_mapping import HEADER_MAPPING


async def dist_master_control(file: UploadFile):

    # -------------------------------
    # Validate file
    # -------------------------------
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file selected.")

    extension = file.filename.split(".")[-1].lower()

    if extension not in ["csv", "psv"]:
        raise HTTPException(
            status_code=400,
            detail="Only CSV and PSV files are allowed."
        )

    # -------------------------------
    # Read file
    # -------------------------------
    content = await file.read()

    try:
        text = content.decode("utf-8-sig")
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to decode uploaded file."
        )

    delimiter = "|" if extension == "psv" else ","

    reader = csv.DictReader(io.StringIO(text), delimiter=delimiter)

    if reader.fieldnames is None:
        raise HTTPException(
            status_code=400,
            detail="Header row not found."
        )

    required_headers = ["Field Name", "Field Type", "Sample"]

    missing_headers = [
        h for h in required_headers
        if h not in reader.fieldnames
    ]

    if missing_headers:
        raise HTTPException(
            status_code=400,
            detail=f"Missing headers : {missing_headers}"
        )

    mapped_row = {}

    print("\nReading File...\n")

    for row in reader:

        print(row)

        field_name = row.get("Field Name")
        sample_value = row.get("Sample")

        if not field_name:
            continue

        field_name = field_name.strip()

        if sample_value:
            sample_value = sample_value.strip()
        else:
            sample_value = None

        if field_name in HEADER_MAPPING:

            model_field = HEADER_MAPPING[field_name]

            mapped_row[model_field] = sample_value

    print("\nMapped Data\n")
    print(mapped_row)

    if not mapped_row:
        raise HTTPException(
            status_code=400,
            detail="No valid fields found."
        )

    try:
        date_fields = ["date_received", "enrollment_date"]

        for field in date_fields:
            value = mapped_row.get(field)

            if value:
                try:
            # Converts "14-01-11" -> datetime.date(2011, 1, 14)
                    mapped_row[field] = datetime.strptime(value, "%d-%m-%y").date()
                except ValueError:
                        raise HTTPException(
                            status_code=400,
                            detail=f"Invalid date format for '{field}': {value}. Expected dd-mm-yy."
                        )

        document = DistributorMaster(**mapped_row)
        print(document.model_dump())
        await document.insert()
        print("Inserted successfully..")

    except Exception as e:
        traceback.print_exc()

        return {
            "error": type(e).__name__,
            "message": repr(e)
        }

    return {
        "success": True,
        "message": "Distributor Master uploaded successfully.",
        "data": document.model_dump()
    }