#!/usr/bin/env python
# coding: utf-8

import io
import click
import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm

parse_dates = [
    "lpep_pickup_datetime",
    "lpep_dropoff_datetime"
]

@click.command()
@click.option('--pg-user', envvar="PG_USER", default='root', help='PostgreSQL user')
@click.option('--pg-pass', envvar="PG_PASS", default='root', help='PostgreSQL password')
@click.option('--pg-host', envvar="PG_HOST", default='localhost', help='PostgreSQL host')
@click.option('--pg-port', envvar="PG_PORT", default=5433, type=int, help='PostgreSQL port')
@click.option('--pg-db', envvar="PG_DB", default='ny_taxi', help='PostgreSQL database name')
@click.option('--url', envvar="URL", default='https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet', help='Data source url')
@click.option('--target-table', envvar="TARGET_TABLE", default='yellow_taxi_data', help='Target table name')
@click.option('--chunksize', envvar="CHUNK_SIZE", default=100000, type=int, help='Chunk size for reading CSV')
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, url, target_table, chunksize):
    """Ingest NYC taxi data into PostgreSQL database."""
    click.echo(f"host: {pg_host} port: {pg_port}")

    file_type = url.split(".")[-1]

    engine = create_engine(f'postgresql+psycopg://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')

    df_iter = pd.read_csv(
        url if file_type == "csv" else io.StringIO(pd.read_parquet(url).to_csv(index = False)),
        parse_dates=parse_dates if file_type == "csv" else [],
        iterator=True,
        chunksize=chunksize,
    )

    click.echo(df_iter)

    first = True

    for df_chunk in tqdm(df_iter):
        if first:
            df_chunk.head(0).to_sql(
                name=target_table,
                con=engine,
                if_exists='replace'
            )
            first = False

        df_chunk.to_sql(
            name=target_table,
            con=engine,
            if_exists='append'
        )

if __name__ == '__main__':
    run()