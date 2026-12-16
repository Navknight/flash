for p in python:3.12.0 node:20.11.1 gcc:10.2.0 java:15.0.2; do
  curl -s localhost:2000/api/v2/packages -H 'Content-Type: application/json' \
    -d "{\"language\":\"${p%%:*}\",\"version\":\"${p##*:}\"}"
  echo
done
