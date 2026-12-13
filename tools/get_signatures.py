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

	print("sigs response");
	print(json.dumps(sig_result, indent=2))

	# make them just an array

	names = []
	for row in sig_result:

		stage_name = row["dataByAlias"]["stage_name"]["value"]
		name = row["dataByAlias"]["name"]["value"]

		display_name = stage_name if stage_name != "" else name

		names.append(display_name)

	return names

# add sigs to the right file in _data/
def inject_sigs(sigs):

	# format them to say "- name: {{their name}}"
	# combine them into a single string delimited by newlines

	# maybe just yaml.dump(sigs)

	sigs_with_yml = ["- name: " + s + "\n" for s in sigs]
	all_sigs = "".join(sigs_with_yml)
	print(all_sigs);

	with open("./_data/members-imported.yml", "w") as f:
		f.write(all_sigs)

def sync_sigs_from_cloud():
	sigs = fetch_sigs()
	print("sigs: ", sigs)
	inject_sigs(sigs)


if __name__ == "__main__":
	sync_sigs_from_cloud()
