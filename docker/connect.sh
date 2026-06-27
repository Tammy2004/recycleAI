docker compose up -d

docker exec -i myproject-db-1 psql -U user -d mydb < ./schema.sql

docker exec -it container-pg psql -U admin -d test_db

