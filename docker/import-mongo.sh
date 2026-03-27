#!/bin/bash
set -e
mongorestore --uri="mongodb://127.0.0.1:27017" --db textbook_db /database/mongo/textbook_db