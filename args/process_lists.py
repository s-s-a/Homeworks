def process_lists(*lists):
    """
    Объединяет все элементы из переданных списков,
    оставляет только уникальные и сортирует их.
    """
    combined_set = set()
    for lst in lists:
        combined_set.update(lst)

    return sorted(combined_set)


# Пример использования
list1 = [1, 5, 3]
list2 = [3, 9, 2, 5]
list3 = [10, 1, 2]
result = process_lists(list1, list2, list3)
print(result)
