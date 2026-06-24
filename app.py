from flask import Flask, render_template, request
import pandas as pd
import pyodbc
import xml.etree.ElementTree as ET
from datetime import datetime

app = Flask(__name__)

def create_value_key(dt):
   return dt.strftime("%y") + dt.strftime("%j") + dt.strftime("%H")

@app.route("/", methods=["GET", "POST"])
def home():


    if request.method == "POST":

        instance = request.form["instance"]
        dbname = request.form["dbname"]
        uname = request.form["uname"]
        password = request.form["password"]

        if "xmlpath" not in request.files:
            return "No XML file uploaded"

        xmlfile = request.files["xmlpath"]

        if xmlfile.filename == "":
            return "Please select an XML file"

        if not xmlfile.filename.lower().endswith(".xml"):
            return "Only XML files are allowed"

        datetime_str = request.form.get("datetime", "").strip()
        date_str = request.form.get("date", "").strip()
        complete_day = request.form.get("complete_day")

        if complete_day:

            if not date_str:
                return "Please select a date"

            dt = datetime.fromisoformat(date_str)

        else:

            if not datetime_str:
                return "Please select date and time"

            dt = datetime.fromisoformat(datetime_str)

        conn = pyodbc.connect(
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={instance};"
            f"DATABASE={dbname};"
            f"UID={uname};"
            f"PWD={password}"
        )

        if complete_day:

            value_keys = []

            for hour in range(24):

                hour_dt = dt.replace(
                    hour=hour,
                    minute=0,
                    second=0,
                    microsecond=0
                )

                value_keys.append(create_value_key(hour_dt))

            key_list = "','".join(value_keys)

            query = (
                f"SELECT * FROM CounterData "
                f"WHERE value_key IN ('{key_list}')"
            )

            display_key = dt.strftime("%y%j")

        else:

            value_key = create_value_key(dt)

            query = (
                f"SELECT * FROM CounterData "
                f"WHERE value_key = '{value_key}'"
            )

            display_key = value_key

        df = pd.read_sql(query, conn)

        conn.close()

        if df.empty:
            return "No Data Found"

        df["value_summary"] = pd.to_numeric(
            df["value_summary"],
            errors="coerce"
        ).fillna(0)

        total_value_summary = df["value_summary"].sum()

        tree = ET.parse(xmlfile)
        root = tree.getroot()

        results = []

        for _, row in df.iterrows():

            value_id = str(row["value_id"]).split(".")[0]

            for entry in root.findall(".//entry"):

                xml_id = entry.get("id", "").strip()

                if xml_id == value_id:

                    variable = entry.get("variable", "Not Found")
                    status = entry.get("status", "Not Found")

                    areakey = "Not Found"
                    medium = "Not Found"
                    plcoverflow = "Not Found"
                    text_id = "Not Found"
                    plcfactor = "Not Found"
                    unit = "Not Found"

                    config = entry.find("config")

                    if config is not None:
                        areakey = config.get("areakey", "Not Found")
                        medium = config.get("medium", "Not Found")
                        plcoverflow = config.get("plcoverflow", "Not Found")
                        text_id = config.get("text_id", "Not Found")
                        plcfactor = config.get("plcfactor", "Not Found")
                        unit = config.get("unit", "Not Found")

                    results.append(
                        {
                            "value_id": value_id,
                            "value_number": row["value_number"],
                            "value_summary": row["value_summary"],
                            "variable": variable,
                            "status": status,
                            "areakey": areakey,
                            "medium": medium,
                            "plcoverflow": plcoverflow,
                            "text_id": text_id,
                            "plcfactor": plcfactor,
                            "unit": unit,
                            "value_key": row["value_key"]
                        }
                    )

                    break

        return render_template(
            "Result.html",
            data=results,
            value_key=display_key,
            total_value_summary=total_value_summary,
            record_count=len(results)
        )

    return render_template("Form.html")


if __name__ == "__main__":
   app.run(debug=True, port=9070)
