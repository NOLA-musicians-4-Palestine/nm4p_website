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

	print("i want [{name: 'their-names'}, {...}, ...]")
	# make them just an array

	return [];

# add sigs to the right file in _data/
def inject_sigs(sigs):

	# format them to say "- name: {{their name}}"
	# combine them into a single string delimited by newlines

	# maybe just yaml.dump(sigs)

	with open("./_data/members.yml", "w") as f:
		f.write(sigs_yml)

def sync_sigs_from_cloud():
	sigs = fetch_sigs()
	#inject_sigs(sigs)


if __name__ == "__main__":
	sync_sigs_from_cloud()
