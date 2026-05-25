df_int.to_sql(
    "int_chamados",
    engine,
    schema="dw_chamados",
    if_exists="replace",
    index=False
)