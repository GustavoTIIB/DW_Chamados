def int_chamados(
    tickets,
    users,
    groups,
    categories
):

    df = tickets.copy()

    # JOIN USERS
    df = df.merge(
        users,
        left_on="users_id_recipient",
        right_on="id",
        how="left",
        suffixes=("", "_user")
    )

    # JOIN GROUPS
    df = df.merge(
        groups,
        left_on="groups_id_assign",
        right_on="id",
        how="left",
        suffixes=("", "_group")
    )

    # JOIN CATEGORIES
    df = df.merge(
        categories,
        left_on="itilcategories_id",
        right_on="id",
        how="left",
        suffixes=("", "_category")
    )

    return df