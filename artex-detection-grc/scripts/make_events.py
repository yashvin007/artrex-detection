"""Write harmless simulated log lines. Nothing is attacked or created on a server."""
from datetime import datetime, timedelta

# start one hour ago, on a 5-minute boundary
start = datetime.now().astimezone() - timedelta(minutes=60)
start = start.replace(minute=start.minute - start.minute % 5, second=0, microsecond=0)
lines = []


def log(seconds, text):
    t = start + timedelta(seconds=seconds)
    lines.append(t.strftime("%Y-%m-%dT%H:%M:%S%z") + " " + text)


# password spray: many users, one try each
for i in range(10):
    log(i * 2, f"event_type=auth src_ip=192.168.56.66 user=user{i} action=failure")
log(25, "event_type=auth src_ip=192.168.56.66 user=user3 action=success")

# normal mistake: one user, several tries
for i in range(6):
    log(600 + i * 10, "event_type=auth src_ip=192.168.56.30 user=alice action=failure")
log(670, "event_type=auth src_ip=192.168.56.30 user=alice action=success")

# web requests: suspicious text, then normal and tricky ones
for i, uri in enumerate(["/index.php?page=../../etc/passwd",
                         "/item.php?id=1%20UNION%20SELECT%20null",
                         "/search?q=%3Cscript%3E"]):
    log(900 + i, f'event_type=web src_ip=192.168.56.66 status=200 uri="{uri}"')
log(950, 'event_type=web src_ip=192.168.56.30 status=200 uri="/index.php"')
log(960, 'event_type=web src_ip=192.168.56.31 status=200 uri="/blog?title=using%20union%20select"')

# file creation records (text only)
log(1000, 'event_type=file action=created process=apache2 path="/var/www/html/uploads/x1219.php"')
log(1010, 'event_type=file action=created process=rsync path="/var/www/html/about.php"')
log(1020, 'event_type=file action=created process=apache2 path="/var/www/html/cache/tpl_01.php"')

# group changes
log(1100, "event_type=priv action=group_add user=svc_web group=sudo actor=www-data")
log(1200, "event_type=priv action=group_add user=newadmin group=sudo actor=root")

# outbound connections (documentation-only IP addresses)
base = "event_type=net direction=outbound src_ip=192.168.56.20 "
log(1300, base + "dest_ip=203.0.113.50 dest_port=4444 bytes_out=500000")
log(1310, base + "dest_ip=203.0.113.10 dest_port=443 bytes_out=2000")
log(1320, base + "dest_ip=198.51.100.10 dest_port=22 bytes_out=900000")

with open("artex_events.log", "w") as f:
    f.write("\n".join(lines) + "\n")
print(len(lines), "events written")
