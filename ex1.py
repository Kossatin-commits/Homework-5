from datetime import datetime

month_num = {
    'january': 1, 'february': 2, 'march': 3, 'april': 4,
    'may': 5, 'june': 6, 'july': 7, 'august': 8,
    'september': 9, 'october': 10, 'november': 11, 'december': 12
}


def parse_moscow_times_date(date_string: str):
    parts = date_string.split(', ')
    year = int(parts[2])
    month_day_parts = parts[1].split(' ')
    month_name = month_day_parts[0].lower()
    day = int(month_day_parts[1])
    month = month_num[month_name]

    return datetime(year, month, day)


def parse_the_guardian_date(date_string: str):
    parts = date_string.split(', ')
    date_nums_str = parts[1].split('.')
    day = int(date_nums_str[0])
    month = int(date_nums_str[1])
    year_two_digits = int(date_nums_str[2])
    year = 2000 + year_two_digits

    return datetime(year, month, day)


def parse_daily_news_date(date_string: str):
    parts = date_string.split(', ')
    date_elements = parts[1].split(' ')
    day = int(date_elements[0])
    month_name = date_elements[1].lower()
    year = int(date_elements[2])
    month = month_num[month_name]

    return datetime(year, month, day)

date_mt = "Wednesday, October 2, 2002"
datetime_mt = parse_moscow_times_date(date_mt)
print(f"The Moscow Times: '{date_mt}' -> {datetime_mt}")

date_tg = "Friday, 11.10.13"
datetime_tg = parse_the_guardian_date(date_tg)
print(f"The Guardian:     '{date_tg}' -> {datetime_tg}")

date_dn = "Thursday, 18 August 1977"
datetime_dn = parse_daily_news_date(date_dn)
print(f"Daily News:       '{date_dn}' -> {datetime_dn}")