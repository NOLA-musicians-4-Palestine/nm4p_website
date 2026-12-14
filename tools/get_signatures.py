import os
import json
import yaml
import requests

    
# get a list of signatures
def fetch_sigs():
    url = "https://cloud.nm4p.net/apps/tables/api/1/views/17/rows"

    response = requests.get(
        url,
        auth = (os.getenv("CALDAV_USERNAME"), os.getenv("CALDAV_PASSWORD")),
        headers = {
                "Accept": "application/json",
            },
            timeout=30,
        )

    response.raise_for_status()
    sig_result = response.json()

    # make them just an array

    names = []
    for row in sig_result:

        name = row["dataByAlias"]["name"]["value"].strip()
        stage_name = row["dataByAlias"]["stage_name"]["value"].strip()

        display_name = ""

        names.append({"name": name, "stage_name": stage_name})

    return names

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
