# Detections explained

## D1 Password spraying
Takes failed logins, groups them into 5-minute blocks, counts different users per source, and flags many users with few tries each.

## D2 Web exploitation attempt
Decodes the requested address, then looks for path traversal, SQL injection or script patterns. A match is an attempt, not proof of success.

## D3 Possible web shell
Finds script files created inside the web folder by a web server process.

## D4 Privileged group change
Finds accounts added to powerful groups. It is critical if a web service account made the change.

## D5 Unusual outbound traffic
Finds connections from the lab server to outside addresses on unexpected ports, and totals the data sent.

A control mapping means a detection supports a control, not that the control is fully met.
