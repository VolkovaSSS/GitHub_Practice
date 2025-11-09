def get_mask_card_number(card_number: str) -> str:
    """Возвращает маску намера карты"""

    if not isinstance(card_number, str):
        raise TypeError("Некорректный номер карты")
    if 12 < len(card_number) < 20:
        hidden_number = ["*" if index in [6, 7, 8, 9, 10, 11] else char for index, char in enumerate(card_number)]
        mask_number = "".join(hidden_number)
        return f"{mask_number[0:4]}  {mask_number[4:8]} {mask_number[8:12]} {mask_number[12:]}"
    else:
        raise ValueError("Некорректный номер карты")


def get_mask_account(account: str) -> str:
    """Возвращает маску намера счета"""

    if not isinstance(account, str):
        raise TypeError("Некорректный номер счета")
    if 14 < len(account) < 35:
        end_str = account[-4:]
        return f"**{end_str}"
    else:
        raise ValueError("Некорректный номер счета")
