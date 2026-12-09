
# Updating

When the containers are updated or restarted it appears to reset a particular setting I need

This sets it:
```
docker exec --user www-data nextcloud-aio-nextcloud \
  php occ config:system:set allow_local_remote_servers \
  --type=boolean --value=true
```

this checks if it's set:
```
docker exec --user www-data nextcloud-aio-nextcloud \
  php occ config:system:get allow_local_remote_servers

```

we have automatic backups and updates happening every sunday at 4am...
