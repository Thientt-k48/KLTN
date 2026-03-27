#!/bin/bash
set -e
neo4j-admin database load neo4j --from-path=/database/neo4j --overwrite-destination=true