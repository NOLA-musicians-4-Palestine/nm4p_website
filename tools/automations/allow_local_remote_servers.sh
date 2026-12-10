#!/bin/bash

# check if allow_local_remote_servers is set
setting="$(ssh nm4p-ovhcloud 'sudo docker exec --user www-data nextcloud-aio-nextcloud php occ config:system:get allow_local_remote_servers')"

echo $setting

if [ "$setting" != "true" ]; then
	echo "allow_local_remote_servers was not set to true. setting it now."

	ssh nm4p-ovhcloud "docker exec --user www-data nextcloud-aio-nextcloud php occ config:system:set allow_local_remote_servers --type=boolean --value=true"
else
	echo "allow_local_remote_servers was set to true. exiting."
fi


