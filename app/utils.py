import json

def dict_list_to_json(dict_list, fileName):
    try:
        json_str = json.dumps(dict_list, ensure_ascii=False)
        with open(fileName, 'w', encoding="utf-8") as file:
            file.write(json_str)
        return json_str
    except(TypeError, ValueError, IOError) as e:
        print(f"Ошибка преобразования словаря в JSON: {e}")
    return None

def json_to_dict_list(fileName):
    try:
        with open(fileName, 'r', encoding="utf-8") as file:
            json_str = file.read()
            dict_list = json.loads(json_str)
        return dict_list
    except(TypeError, ValueError, IOError) as e:
        print(f"Ошибка при преобразовании JSON в словарь: {e}")
        return None