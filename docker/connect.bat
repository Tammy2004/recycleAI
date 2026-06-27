docker compose up -d

Get-Content .\schema.sql | docker exec -i container-pg psql -U admin -d test_db

docker exec -it container-pg psql -U admin -d test_db

