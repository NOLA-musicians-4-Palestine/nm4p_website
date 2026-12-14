import frontmatter
import os
import pytz
import yaml
import datetime
import requests
from pathlib import PurePosixPath, Path
from caldav import get_davclient
from slugify import slugify

def read_event_template(path):
    with open(path) as fh:
        post = frontmatter.load(fh)
    return post
    
def get_flyer(attachment_params):
	# download the attachment

	## use the ID to make a WebDAV request for a direct download link
	file_id = attachment_params["X-NC-FILE-ID"]

	url = "https://cloud.nm4p.net/ocs/v2.php/apps/dav/api/v1/direct"

	response = requests.post(
		url,
		auth = (os.getenv("CALDAV_USERNAME"), os.getenv("CALDAV_PASSWORD")),
		headers = {
				"Accept": "application/json",
				"OCS-APIRequest": "true",
			},
			json={
				"fileId": file_id,
				"expirationTime": 300,
			},
			timeout=30,
		)

	response.raise_for_status()
	result = response.json()

	direct_link = result["ocs"]["data"]["url"]

	## construct the name and path to save the file

	extension = Path(attachment_params.get("FILENAME", "")).suffix
	filename = slugify(PurePosixPath(attachment_params["FILENAME"]).stem) + extension
	file_path = f"assets/images/event_flyers/{filename}"

	## download the file

	with requests.get(direct_link, stream=True, timeout=60) as response:
		response.raise_for_status()

		with open(file_path, "wb") as f:
			for chunk in response.iter_content(chunk_size=1024 * 1024):
				if chunk:
					f.write(chunk)

	return filename

def create_post_from_event(event):
	start = event.decoded("dtstart")
	end = event.decoded("dtend")

	day = start.date() if isinstance(start, datetime.datetime) else start
	is_all_day = isinstance(start, datetime.date) and not isinstance(start, datetime.datetime)

	post = read_event_template("_events/no-more.md")

	post.metadata["title"] = event.decoded("summary")
	post.metadata["date"] = day.isoformat()

	if event.get("attach") is not None:
		# if it's a list get the first one
		attachment_params = event.get("attach")[0].params if isinstance(event.get("attach"), list) else event.get("attach").params
		post.metadata["flyer"] = get_flyer(attachment_params)
	else:
		post.metadata["flyer"] = ""


	if not is_all_day:
		post.metadata["time"] = f"{start.time()}"

	if "location" in event:
		post.metadata["location"] = event.decoded("location")

	post.content = event.decoded("description")
	return post


def populate_solidarity_calendar():
	print("Connecting to NM4P Cloud to populate the Solidarity Calendar")

	with get_davclient() as client:
		print("Connecting to NM4P Cloud Server")

		# expects login creds as Environment Variables
		solidarity_network_calendar = client.calendar(url="https://cloud.nm4p.net/remote.php/dav/calendars/nomis/solidarity-network/")

		# Search for events
		events = solidarity_network_calendar.search(
			start = datetime.datetime.now(),
			end = datetime.datetime.now() + datetime.timedelta(weeks=6),
			event = True,
			expand = True,
		)
		print(f"Found {len(events)} events in the next 6 weeks")

		posts = [create_post_from_event(event.component) for event in events]
		for post in posts:
			post_path = f"./_events/{post.metadata['date']}-{slugify(post.metadata['title'])}.md"
			print(post_path)
			with open(post_path, "w") as f:
				f.write(frontmatter.dumps(post))


if __name__ == "__main__":
	populate_solidarity_calendar()
