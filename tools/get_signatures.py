import os
import json
import yaml
import requests
    
# get a list of signatures
def fetch_sigs():

    table_id = 18

    # first get the table schema
    table_scheme_response = requests.get(
        f"https://cloud.nm4p.net/ocs/v2.php/apps/tables/api/2/tables/scheme/{table_id}",
        auth = (os.getenv("CALDAV_USERNAME"), os.getenv("CALDAV_PASSWORD")),
        headers={"OCS-APIRequest": "true", "Accept": "application/json"},
        timeout=15,
    )

    table_scheme_response.raise_for_status()
    table_scheme = table_scheme_response.json()

    print("got table scheme")

    # map technical names to column info objects
    column_infos = { col["id"]: col for col in table_scheme["ocs"]["data"]["columns"] } 

    # print(json.dumps(column_infos, indent=2))

    # Get rows
    response = requests.get(
        f"https://cloud.nm4p.net/apps/tables/api/1/tables/{table_id}/rows",
        auth = (os.getenv("CALDAV_USERNAME"), os.getenv("CALDAV_PASSWORD")),
        headers = { "Accept": "application/json" },
        timeout=30,
    )

    response.raise_for_status()
    signature_rows = response.json()

    print("Got Signatures Data")

    # reformat signature rows to a list of dictionaries keyed by column technical name
    rows_with_data_by_alias = [
        {
            column_infos[row_data["columnId"]]["technicalName"]: row_data["value"]
            for row_data in row["data"]
        } 
        for row in signature_rows
    ]

    #print(json.dumps(rows_with_data_by_alias, indent=2))

    def get_cell_content_from_row(row, target_col_name):
        #print(target_col_name)
        #print(json.dumps(row))

        target_col_id = next(c["id"] for c in table_scheme["ocs"]["data"]["columns"] if c["technicalName"] == target_col_name)

        if target_col_name in row:
            return row[target_col_name]
        else:
            col_info = column_infos[target_col_id]
            content_type = col_info["type"]
            default_value = col_info[content_type + "Default"]
            return default_value


    
    # make them just an array of people objects {name, stage_name}
    people = []
    for row in rows_with_data_by_alias:
        #print(json.dumps(row["data"], indent=2))

        name = get_cell_content_from_row(row, "name").strip();
        stage_name = get_cell_content_from_row(row, "stage_name").strip();

        signed = get_cell_content_from_row(row, "signed_solidarity_statement") == "true";
        publish = get_cell_content_from_row(row, "publish") == "true";

        if signed and publish:
            people.append({"name": name, "stage_name": stage_name})

    return people

# add sigs to the right file in _data/
def inject_sigs(sigs):
    
    sigs_str = yaml.dump(sigs)

    print(sigs_str);

    with open("./_data/members.yml", "w") as f:
        f.write(sigs_str)

def sync_sigs_from_cloud():
    sigs = fetch_sigs()
    #print("sigs: ", sigs)
    inject_sigs(sigs)


if __name__ == "__main__":
    sync_sigs_from_cloud()
