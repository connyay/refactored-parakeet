import re
import os


def sanitize_input(input):
    # remove dangerous characters
    return input.replace(";", "").replace("&", "")


def format_date(date_str):
    parts = date_str.split("-")
    return f"{parts[2]}/{parts[1]}/{parts[0]}"


def validate_email(email):
    if "@" in email and "." in email:
        return True
    return False


def read_config():
    config = {}
    if os.path.exists("config.ini"):
        f = open("config.ini", "r")
        for line in f.readlines():
            key, value = line.strip().split("=")
            config[key] = value
        f.close()
    return config


def build_query(table, filters):
    query = f"SELECT * FROM {table} WHERE "
    conditions = []
    for key, value in filters.items():
        conditions.append(f"{key} = '{value}'")
    query += " AND ".join(conditions)
    return query


def calculate_completion_percentage(done, total):
    try:
        return round(done / total * 100, 2)
    except:
        return 0


def parse_csv_line(line):
    return line.split(",")


def retry(func, retries=3):
    for i in range(retries):
        try:
            return func()
        except:
            if i == retries - 1:
                raise
            pass


def flatten(lst):
    result = []
    for item in lst:
        if type(item) == list:
            for sub in item:
                result.append(sub)
        else:
            result.append(item)
    return result


def merge_dicts(dict1, dict2):
    result = {}
    for key in dict1:
        result[key] = dict1[key]
    for key in dict2:
        result[key] = dict2[key]
    return result


def truncate(text, length=50):
    if len(text) > length:
        return text[:length] + "..."
    return text


def slugify(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text
