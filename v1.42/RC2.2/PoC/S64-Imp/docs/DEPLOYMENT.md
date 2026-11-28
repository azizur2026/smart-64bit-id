# Deployment (from zero)

## Prerequisites

- Docker + Compose, g++ (C++17), Python 3.8+, psycopg2 (`pip3 install --user psycopg2-binary`)

## 0. Dolibarr first — it creates the shared network

The S64 compose file declares `s64-dolibarr_dolibarr_net` as **external**, so it must exist
before Step 1.

    cd ~/Downloads/S64-Dolibarr && docker compose up -d
    docker network ls | grep dolibarr     # expect s64-dolibarr_dolibarr_net

Or create it explicitly, without starting Dolibarr yet:

    docker network create s64-dolibarr_dolibarr_net

## 1. S64 stack

    cd ~/Downloads/S64-Imp
    docker compose up -d          # db, odoo, engine-a, engine-b

Ports: Odoo `127.0.0.1:8069`, PostgreSQL `127.0.0.1:55432`, engine ports internal only.

## 2. Database

    docker compose exec -T db psql -U odoo -d postgres -c "CREATE DATABASE s64;"
    docker compose exec -T db psql -U odoo -d s64 < sql/001_schema.sql   # schema only
    docker compose exec -T db psql -U odoo -d s64 < sql/002_seed.sql     # engines + sequence + watermark (re-runnable)

`sql/001_schema.sql` is generated from the validated model (pg_dump --schema-only).
`sql/900_reset.sql` DROPs all three schemas with CASCADE and is **PoC reset only**;
never run it during deployment.

## 3. Native library

    cd native
    g++ -std=c++17 -O2 -fPIC -Iinclude -shared src/logger.cpp src/controller.cpp src/capi.cpp -o build/libs64.so
    g++ -std=c++17 -O2 -Iinclude tests/test_core.cpp src/logger.cpp src/controller.cpp -o build/s64_tests && ./build/s64_tests
    cd .. && cp native/build/libs64.so addons/s64_odoo/libs64.so

## 4. Dolibarr extrafield

Dolibarr is already running from Step 0. Bootstrap the contact extrafield (SQL, not UI):

    set -a; . ~/Downloads/S64-Dolibarr/.env; set +a   # Dolibarr env, not S64
    docker exec s64_dolibarr_db mariadb -uroot -p"$DB_ROOT_PASSWORD" "$DOLI_DB_NAME" < ~/Downloads/S64-Imp/sql/dolibarr/002_extrafield_bootstrap.sql

## 5. Environment (S64-Imp/.env)

    POSTGRES_PASSWORD=...
    DOLI_APIKEY=...

`docker-compose.yml` forwards `DOLI_URL=http://s64_dolibarr_app:80` to engine-b and joins
`s64-dolibarr_dolibarr_net`.

## 6. Odoo module

    set -a; . ./.env; set +a           # S64 env: exports POSTGRES_PASSWORD
    docker compose exec -T odoo odoo -d s64_poc -i s64_odoo --stop-after-init \
      --db_host=db --db_user=odoo --db_password="$POSTGRES_PASSWORD"
    docker compose restart odoo

## 7. Run the CLI (must be inside the network)

    set -a; . ./.env; set +a
    docker compose exec -T engine-b python3 /opt/s64/cli/s64 -L1 allocate --class=1 --engine=43

## 8. Tests

    docker compose exec -T engine-b python3 /opt/s64/tests/test_integrity.py
    docker compose exec -T engine-b python3 /opt/s64/tests/test_concurrency.py
    python3 tests/test_negative.py && python3 tests/test_vet.py && python3 tests/test_admin.py
    cd native && ./build/s64_tests
