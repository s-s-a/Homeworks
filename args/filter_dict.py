def filter_dict(source_dict, *keys_to_keep):
    """
    Возвращает новый словарь, отфильтрованный по переданным ключам.
    """
    filtered = {}
    for key in keys_to_keep:
        if key in source_dict:
            filtered[key] = source_dict[key]
    return filtered


# Пример использования
user_profile = {
    "username": "johndoe",
    "email": "john.doe@example.com",
    "password_hash": "...",
    "last_login": "2023-10-26",
    "is_active": True,
}
public_profile = filter_dict(user_profile, "username", "last_login", "non_existent_key")
print(public_profile)
