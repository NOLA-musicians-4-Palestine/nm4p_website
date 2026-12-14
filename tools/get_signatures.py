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

	#print("sigs response");
	#print(json.dumps(sig_result, indent=2))

	# make them just an array

	names = []
	for row in sig_result:

		stage_name = row["dataByAlias"]["stage_name"]["value"].strip()
		name = row["dataByAlias"]["name"]["value"].strip()

		display_name = ""

		if stage_name == "" or name.lower() == stage_name.lower():
			display_name = name
		else:
			display_name = f"{name} ({stage_name})"

		names.append(display_name)

	return names

# add sigs to the right file in _data/
def inject_sigs(sigs):

	sigs_str = "".join(["- name: " + s + "\n" for s in sigs])

	print(sigs_str);

	with open("./_data/members.yml", "w") as f:
		f.write(sigs_str)

def sync_sigs_from_cloud():
	sigs = fetch_sigs()
	#print("sigs: ", sigs)
	inject_sigs(sigs)


if __name__ == "__main__":
	sync_sigs_from_cloud()
