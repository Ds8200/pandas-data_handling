"""
============================================================================
דוגמאות מקיפות ל-Pandas Date and Time Manipulation
============================================================================
קובץ זה מדגים את כל הדרכים לעבוד עם תאריכים ושעות ב-pandas:
- יצירת תאריכים ושעות
- חילוץ חלקי תאריך
- חישובי זמן
- פורמט תאריכים
- timezone
- timedelta
- ועוד
============================================================================
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# יצירת תיקיית csv/datetime אם היא לא קיימת
os.makedirs('csv/datetime', exist_ok=True)

# ============================================================================
# חלק 1: יצירת תאריכים ושעות
# ============================================================================
print("=" * 80)
print("חלק 1: יצירת תאריכים ושעות")
print("=" * 80)

print("\n1.1 יצירת Timestamp בודד:")
ts = pd.Timestamp('2024-01-15')
print(f"pd.Timestamp('2024-01-15') = {ts}")
print(f"סוג: {type(ts)}")
print("\n")

# שמירה ל-CSV
pd.Series([ts], name='timestamp').to_csv('csv/datetime/1_1_timestamp_single.csv', index=False)
print("csv/datetime/1_1_timestamp_single.csv נשמר")
print("\n")

print("1.2 יצירת Timestamp עם שעה:")
ts_with_time = pd.Timestamp('2024-01-15 14:30:00')
print(f"pd.Timestamp('2024-01-15 14:30:00') = {ts_with_time}")
print("\n")

# שמירה ל-CSV
pd.Series([ts_with_time], name='timestamp').to_csv('csv/datetime/1_2_timestamp_with_time.csv', index=False)
print("csv/datetime/1_2_timestamp_with_time.csv נשמר")
print("\n")

print("1.3 יצירת DatetimeIndex - טווח תאריכים:")
date_range = pd.date_range('2024-01-01', periods=10, freq='D')
print("pd.date_range('2024-01-01', periods=10, freq='D'):")
print(date_range)
print("\n")

# שמירה ל-CSV
pd.Series(date_range, name='date').to_csv('csv/datetime/1_3_date_range.csv', index=False)
print("csv/datetime/1_3_date_range.csv נשמר")
print("\n")

print("1.4 יצירת DatetimeIndex - טווח תאריכים עם סיום:")
date_range_end = pd.date_range(start='2024-01-01', end='2024-01-10', freq='D')
print("pd.date_range(start='2024-01-01', end='2024-01-10', freq='D'):")
print(date_range_end)
print("\n")

# שמירה ל-CSV
pd.Series(date_range_end, name='date').to_csv('csv/datetime/1_4_date_range_end.csv', index=False)
print("csv/datetime/1_4_date_range_end.csv נשמר")
print("\n")

print("1.5 תדירויות שונות (freq):")
print("  - 'D' - יומי")
print("  - 'W' - שבועי")
print("  - 'ME' - חודשי (סוף חודש) - מומלץ להשתמש ב-ME במקום M")
print("  - 'MS' - חודשי (תחילת חודש)")
print("  - 'QE' - רבעוני (סוף רבעון) - מומלץ להשתמש ב-QE במקום Q")
print("  - 'YE' - שנתי (סוף שנה) - מומלץ להשתמש ב-YE במקום Y")
print("  - 'h' - שעתי - מומלץ להשתמש ב-h במקום H")
print("  - 'T' או 'min' - דקתי")
print("  - 'S' - שניות")
print("\n")

print("1.6 דוגמאות לתדירויות שונות:")
weekly = pd.date_range('2024-01-01', periods=5, freq='W')
monthly = pd.date_range('2024-01-01', periods=5, freq='ME')
hourly = pd.date_range('2024-01-01', periods=5, freq='h')

print("שבועי (W):")
print(weekly)
print("\n")

print("חודשי (M):")
print(monthly)
print("\n")

print("שעתי (H):")
print(hourly)
print("\n")

# שמירה ל-CSV
pd.Series(weekly, name='date').to_csv('csv/datetime/1_6_weekly_freq.csv', index=False)
pd.Series(monthly, name='date').to_csv('csv/datetime/1_6_monthly_freq.csv', index=False)
pd.Series(hourly, name='date').to_csv('csv/datetime/1_6_hourly_freq.csv', index=False)
print("csv/datetime/1_6_weekly_freq.csv, 1_6_monthly_freq.csv, 1_6_hourly_freq.csv נשמרו")
print("\n")

# ============================================================================
# חלק 2: המרת מחרוזות לתאריכים
# ============================================================================
print("\n" + "=" * 80)
print("חלק 2: המרת מחרוזות לתאריכים")
print("=" * 80)

print("\n2.1 המרת מחרוזת פשוטה:")
date_str = '2024-01-15'
date_converted = pd.to_datetime(date_str)
print(f"pd.to_datetime('2024-01-15') = {date_converted}")
print("\n")

# שמירה ל-CSV
pd.Series([date_converted], name='date').to_csv('csv/datetime/2_1_convert_string.csv', index=False)
print("csv/datetime/2_1_convert_string.csv נשמר")
print("\n")

print("2.2 המרת מחרוזת עם שעה:")
datetime_str = '2024-01-15 14:30:00'
datetime_converted = pd.to_datetime(datetime_str)
print(f"pd.to_datetime('2024-01-15 14:30:00') = {datetime_converted}")
print("\n")

# שמירה ל-CSV
pd.Series([datetime_converted], name='datetime').to_csv('csv/datetime/2_2_convert_datetime_string.csv', index=False)
print("csv/datetime/2_2_convert_datetime_string.csv נשמר")
print("\n")

print("2.3 המרת רשימת מחרוזות:")
date_strings = ['2024-01-15', '2024-02-20', '2024-03-25']
dates = pd.to_datetime(date_strings)
print("pd.to_datetime(['2024-01-15', '2024-02-20', '2024-03-25']):")
print(dates)
print("\n")

# שמירה ל-CSV
pd.Series(dates, name='date').to_csv('csv/datetime/2_3_convert_list_strings.csv', index=False)
print("csv/datetime/2_3_convert_list_strings.csv נשמר")
print("\n")

print("2.4 המרת עמודה ב-DataFrame:")
df_dates = pd.DataFrame({
    'date_str': ['2024-01-15', '2024-02-20', '2024-03-25'],
    'value': [10, 20, 30]
})

print("DataFrame לפני המרה:")
print(df_dates)
print(f"סוג עמודת date_str: {df_dates['date_str'].dtype}")
print("\n")

df_dates['date'] = pd.to_datetime(df_dates['date_str'])
print("DataFrame אחרי המרה:")
print(df_dates)
print(f"סוג עמודת date: {df_dates['date'].dtype}")
print("\n")

# שמירה ל-CSV
df_dates.to_csv('csv/datetime/2_4_convert_dataframe_column.csv', index=False)
print("csv/datetime/2_4_convert_dataframe_column.csv נשמר")
print("\n")

print("2.5 המרה עם format ספציפי:")
date_formatted = pd.to_datetime('15/01/2024', format='%d/%m/%Y')
print(f"pd.to_datetime('15/01/2024', format='%d/%m/%Y') = {date_formatted}")
print("\n")

# שמירה ל-CSV
pd.Series([date_formatted], name='date').to_csv('csv/datetime/2_5_convert_with_format.csv', index=False)
print("csv/datetime/2_5_convert_with_format.csv נשמר")
print("\n")

print("2.6 המרה עם errors='coerce' (ערכים לא תקינים יהפכו ל-NaT):")
mixed_dates = ['2024-01-15', 'invalid', '2024-03-25', '2024-04-10']
dates_safe = pd.to_datetime(mixed_dates, errors='coerce')
print("pd.to_datetime(..., errors='coerce'):")
print(dates_safe)
print("\n")

# שמירה ל-CSV
pd.Series(dates_safe, name='date').to_csv('csv/datetime/2_6_convert_with_errors_coerce.csv', index=False)
print("csv/datetime/2_6_convert_with_errors_coerce.csv נשמר")
print("\n")

# ============================================================================
# חלק 3: חילוץ חלקי תאריך
# ============================================================================
print("\n" + "=" * 80)
print("חלק 3: חילוץ חלקי תאריך")
print("=" * 80)

# יצירת Series עם תאריכים
dates_series = pd.Series(pd.date_range('2024-01-01', periods=12, freq='ME'))

print("\n3.1 Series עם תאריכים:")
print(dates_series.head())
print("\n")

# שמירה ל-CSV
dates_series.to_csv('csv/datetime/3_1_dates_series.csv', index=True)
print("csv/datetime/3_1_dates_series.csv נשמר")
print("\n")

print("3.2 חילוץ שנה:")
print("dates_series.dt.year:")
print(dates_series.dt.year)
print("\n")

# שמירה ל-CSV
dates_series.dt.year.to_csv('csv/datetime/3_2_extract_year.csv', index=True)
print("csv/datetime/3_2_extract_year.csv נשמר")
print("\n")

print("3.3 חילוץ חודש:")
print("dates_series.dt.month:")
print(dates_series.dt.month)
print("\n")

# שמירה ל-CSV
dates_series.dt.month.to_csv('csv/datetime/3_3_extract_month.csv', index=True)
print("csv/datetime/3_3_extract_month.csv נשמר")
print("\n")

print("3.4 חילוץ יום:")
print("dates_series.dt.day:")
print(dates_series.dt.day)
print("\n")

# שמירה ל-CSV
dates_series.dt.day.to_csv('csv/datetime/3_4_extract_day.csv', index=True)
print("csv/datetime/3_4_extract_day.csv נשמר")
print("\n")

print("3.5 חילוץ יום בשבוע (0=Monday, 6=Sunday):")
print("dates_series.dt.dayofweek:")
print(dates_series.dt.dayofweek)
print("\n")

# שמירה ל-CSV
dates_series.dt.dayofweek.to_csv('csv/datetime/3_5_extract_dayofweek.csv', index=True)
print("csv/datetime/3_5_extract_dayofweek.csv נשמר")
print("\n")

print("3.6 חילוץ שם יום בשבוע:")
print("dates_series.dt.day_name():")
print(dates_series.dt.day_name())
print("\n")

# שמירה ל-CSV
dates_series.dt.day_name().to_csv('csv/datetime/3_6_extract_day_name.csv', index=True)
print("csv/datetime/3_6_extract_day_name.csv נשמר")
print("\n")

print("3.7 חילוץ שם חודש:")
print("dates_series.dt.month_name():")
print(dates_series.dt.month_name())
print("\n")

# שמירה ל-CSV
dates_series.dt.month_name().to_csv('csv/datetime/3_7_extract_month_name.csv', index=True)
print("csv/datetime/3_7_extract_month_name.csv נשמר")
print("\n")

print("3.8 חילוץ שעה, דקה, שנייה:")
datetime_series = pd.Series(pd.date_range('2024-01-01 08:30:45', periods=5, freq='h'))
print("Series עם תאריכים ושעות:")
print(datetime_series)
print("\n")

print("שעה:")
print(datetime_series.dt.hour)
print("\n")

print("דקה:")
print(datetime_series.dt.minute)
print("\n")

print("שנייה:")
print(datetime_series.dt.second)
print("\n")

# שמירה ל-CSV
datetime_series.to_csv('csv/datetime/3_8_datetime_series.csv', index=True)
datetime_series.dt.hour.to_csv('csv/datetime/3_8_extract_hour.csv', index=True)
datetime_series.dt.minute.to_csv('csv/datetime/3_8_extract_minute.csv', index=True)
datetime_series.dt.second.to_csv('csv/datetime/3_8_extract_second.csv', index=True)
print("csv/datetime/3_8_datetime_series.csv, 3_8_extract_hour.csv, 3_8_extract_minute.csv, 3_8_extract_second.csv נשמרו")
print("\n")

print("3.9 חילוץ רבעון (quarter):")
print("dates_series.dt.quarter:")
print(dates_series.dt.quarter)
print("\n")

# שמירה ל-CSV
dates_series.dt.quarter.to_csv('csv/datetime/3_9_extract_quarter.csv', index=True)
print("csv/datetime/3_9_extract_quarter.csv נשמר")
print("\n")

print("3.10 חילוץ שבוע בשנה:")
print("dates_series.dt.isocalendar().week:")
print(dates_series.dt.isocalendar().week)
print("\n")

# שמירה ל-CSV
dates_series.dt.isocalendar().week.to_csv('csv/datetime/3_10_extract_week.csv', index=True)
print("csv/datetime/3_10_extract_week.csv נשמר")
print("\n")

print("3.11 חילוץ יום בשנה (1-365/366):")
print("dates_series.dt.dayofyear:")
print(dates_series.dt.dayofyear)
print("\n")

# שמירה ל-CSV
dates_series.dt.dayofyear.to_csv('csv/datetime/3_11_extract_dayofyear.csv', index=True)
print("csv/datetime/3_11_extract_dayofyear.csv נשמר")
print("\n")

# ============================================================================
# חלק 4: פורמט תאריכים
# ============================================================================
print("\n" + "=" * 80)
print("חלק 4: פורמט תאריכים")
print("=" * 80)

print("\n4.1 המרת תאריך למחרוזת עם strftime:")
date_example = pd.Timestamp('2024-01-15 14:30:00')
print(f"תאריך: {date_example}")
print(f"פורמט YYYY-MM-DD: {date_example.strftime('%Y-%m-%d')}")
print(f"פורמט DD/MM/YYYY: {date_example.strftime('%d/%m/%Y')}")
print(f"פורמט עם שם חודש: {date_example.strftime('%d %B %Y')}")
print(f"פורמט עם שם יום: {date_example.strftime('%A, %d %B %Y')}")
print("\n")

# שמירה ל-CSV
formats_df = pd.DataFrame({
    'format_type': ['YYYY-MM-DD', 'DD/MM/YYYY', 'Month Name', 'Day Name'],
    'formatted': [
        date_example.strftime('%Y-%m-%d'),
        date_example.strftime('%d/%m/%Y'),
        date_example.strftime('%d %B %Y'),
        date_example.strftime('%A, %d %B %Y')
    ]
})
formats_df.to_csv('csv/datetime/4_1_strftime_formats.csv', index=False)
print("csv/datetime/4_1_strftime_formats.csv נשמר")
print("\n")

print("4.2 פורמט על Series:")
dates_formatted = dates_series.dt.strftime('%Y-%m-%d')
print("dates_series.dt.strftime('%Y-%m-%d'):")
print(dates_formatted.head())
print("\n")

# שמירה ל-CSV
dates_formatted.to_csv('csv/datetime/4_2_strftime_series.csv', index=True)
print("csv/datetime/4_2_strftime_series.csv נשמר")
print("\n")

print("4.3 פורמטים נפוצים:")
print("  - '%Y-%m-%d' - 2024-01-15")
print("  - '%d/%m/%Y' - 15/01/2024")
print("  - '%B %d, %Y' - January 15, 2024")
print("  - '%A, %B %d' - Monday, January 15")
print("  - '%Y-%m-%d %H:%M:%S' - 2024-01-15 14:30:00")
print("\n")

# ============================================================================
# חלק 5: חישובי זמן (Timedelta)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 5: חישובי זמן (Timedelta)")
print("=" * 80)

print("\n5.1 יצירת Timedelta:")
td1 = pd.Timedelta(days=5)
td2 = pd.Timedelta(hours=12)
td3 = pd.Timedelta(weeks=2)

print(f"5 ימים: {td1}")
print(f"12 שעות: {td2}")
print(f"2 שבועות: {td3}")
print("\n")

# שמירה ל-CSV
timedeltas_df = pd.DataFrame({
    'description': ['5 ימים', '12 שעות', '2 שבועות'],
    'timedelta': [td1, td2, td3]
})
timedeltas_df.to_csv('csv/datetime/5_1_timedelta_creation.csv', index=False)
print("csv/datetime/5_1_timedelta_creation.csv נשמר")
print("\n")

print("5.2 חישוב הפרש בין תאריכים:")
date1 = pd.Timestamp('2024-01-15')
date2 = pd.Timestamp('2024-01-20')
diff = date2 - date1
print(f"הפרש בין {date2} ל-{date1}: {diff}")
print(f"מספר ימים: {diff.days}")
print("\n")

# שמירה ל-CSV
diff_df = pd.DataFrame({
    'date1': [date1],
    'date2': [date2],
    'difference': [diff],
    'days': [diff.days]
})
diff_df.to_csv('csv/datetime/5_2_date_difference.csv', index=False)
print("csv/datetime/5_2_date_difference.csv נשמר")
print("\n")

print("5.3 חישוב תאריך עתידי:")
future_date = date1 + pd.Timedelta(days=30)
print(f"{date1} + 30 ימים = {future_date}")
print("\n")

# שמירה ל-CSV
future_df = pd.DataFrame({
    'original_date': [date1],
    'days_added': [30],
    'future_date': [future_date]
})
future_df.to_csv('csv/datetime/5_3_future_date.csv', index=False)
print("csv/datetime/5_3_future_date.csv נשמר")
print("\n")

print("5.4 חישוב תאריך עבר:")
past_date = date1 - pd.Timedelta(weeks=2)
print(f"{date1} - 2 שבועות = {past_date}")
print("\n")

# שמירה ל-CSV
past_df = pd.DataFrame({
    'original_date': [date1],
    'weeks_subtracted': [2],
    'past_date': [past_date]
})
past_df.to_csv('csv/datetime/5_4_past_date.csv', index=False)
print("csv/datetime/5_4_past_date.csv נשמר")
print("\n")

print("5.5 חישובי זמן על Series:")
dates_with_diff = pd.Series(pd.date_range('2024-01-01', periods=10, freq='D'))
dates_with_diff = dates_with_diff.to_frame('date')
dates_with_diff['days_from_start'] = (dates_with_diff['date'] - dates_with_diff['date'].iloc[0]).dt.days
dates_with_diff['next_week'] = dates_with_diff['date'] + pd.Timedelta(days=7)

print("DataFrame עם חישובי זמן:")
print(dates_with_diff)
print("\n")

# שמירה ל-CSV
dates_with_diff.to_csv('csv/datetime/5_5_timedelta_series.csv', index=False)
print("csv/datetime/5_5_timedelta_series.csv נשמר")
print("\n")

print("5.6 חילוץ חלקי Timedelta:")
td_example = pd.Timedelta(days=5, hours=12, minutes=30)
print(f"Timedelta: {td_example}")
print(f"ימים: {td_example.days}")
print(f"שניות כולל: {td_example.total_seconds()}")
print(f"שעות כולל: {td_example.total_seconds() / 3600}")
print("\n")

# שמירה ל-CSV
td_parts_df = pd.DataFrame({
    'property': ['ימים', 'שניות כולל', 'שעות כולל'],
    'value': [td_example.days, td_example.total_seconds(), td_example.total_seconds() / 3600]
})
td_parts_df.to_csv('csv/datetime/5_6_timedelta_parts.csv', index=False)
print("csv/datetime/5_6_timedelta_parts.csv נשמר")
print("\n")

# ============================================================================
# חלק 6: עבודה עם Timezone
# ============================================================================
print("\n" + "=" * 80)
print("חלק 6: עבודה עם Timezone")
print("=" * 80)

print("\n6.1 יצירת תאריך עם timezone:")
tz_date = pd.Timestamp('2024-01-15 14:30:00', tz='UTC')
print(f"תאריך עם UTC: {tz_date}")
print("\n")

# שמירה ל-CSV
pd.Series([tz_date], name='timestamp').to_csv('csv/datetime/6_1_timestamp_with_tz.csv', index=False)
print("csv/datetime/6_1_timestamp_with_tz.csv נשמר")
print("\n")

print("6.2 המרת timezone:")
tz_ist = tz_date.tz_convert('Asia/Jerusalem')
print(f"לאסיה/ירושלים: {tz_ist}")
print("\n")

# שמירה ל-CSV
tz_conversion_df = pd.DataFrame({
    'original': [tz_date],
    'converted': [tz_ist]
})
tz_conversion_df.to_csv('csv/datetime/6_2_timezone_conversion.csv', index=False)
print("csv/datetime/6_2_timezone_conversion.csv נשמר")
print("\n")

print("6.3 הוספת timezone לתאריך קיים:")
naive_date = pd.Timestamp('2024-01-15 14:30:00')
aware_date = naive_date.tz_localize('UTC')
print(f"תאריך ללא timezone: {naive_date}")
print(f"תאריך עם timezone: {aware_date}")
print("\n")

# שמירה ל-CSV
tz_localize_df = pd.DataFrame({
    'naive': [naive_date],
    'aware': [aware_date]
})
tz_localize_df.to_csv('csv/datetime/6_3_timezone_localize.csv', index=False)
print("csv/datetime/6_3_timezone_localize.csv נשמר")
print("\n")

print("6.4 הסרת timezone:")
back_to_naive = aware_date.tz_localize(None)
print(f"חזרה ללא timezone: {back_to_naive}")
print("\n")

# שמירה ל-CSV
tz_remove_df = pd.DataFrame({
    'with_tz': [aware_date],
    'without_tz': [back_to_naive]
})
tz_remove_df.to_csv('csv/datetime/6_4_timezone_remove.csv', index=False)
print("csv/datetime/6_4_timezone_remove.csv נשמר")
print("\n")

# ============================================================================
# חלק 7: בחירה וסינון לפי תאריכים
# ============================================================================
print("\n" + "=" * 80)
print("חלק 7: בחירה וסינון לפי תאריכים")
print("=" * 80)

# יצירת DataFrame עם אינדקס תאריך
df_ts = pd.DataFrame({
    'value': np.random.randint(100, 1000, size=30),
    'category': np.random.choice(['A', 'B', 'C'], size=30)
}, index=pd.date_range('2024-01-01', periods=30, freq='D'))

print("\n7.1 DataFrame עם אינדקס תאריך:")
print(df_ts.head())
print("\n")

# שמירה ל-CSV
df_ts.to_csv('csv/datetime/7_1_dataframe_with_date_index.csv', index=True)
print("csv/datetime/7_1_dataframe_with_date_index.csv נשמר")
print("\n")

print("7.2 בחירת טווח תאריכים:")
selected = df_ts['2024-01-10':'2024-01-15']
print("df_ts['2024-01-10':'2024-01-15']:")
print(selected)
print("\n")

# שמירה ל-CSV
selected.to_csv('csv/datetime/7_2_date_range_selection.csv', index=True)
print("csv/datetime/7_2_date_range_selection.csv נשמר")
print("\n")

print("7.3 בחירת חודש ספציפי:")
january = df_ts.loc['2024-01']
print("df_ts.loc['2024-01']:")
print(january.head())
print("\n")

# שמירה ל-CSV
january.to_csv('csv/datetime/7_3_month_selection.csv', index=True)
print("csv/datetime/7_3_month_selection.csv נשמר")
print("\n")

print("7.4 בחירת שנה ספציפית:")
year_2024 = df_ts.loc['2024']
print("df_ts.loc['2024']:")
print(year_2024.head())
print("\n")

# שמירה ל-CSV
year_2024.to_csv('csv/datetime/7_4_year_selection.csv', index=True)
print("csv/datetime/7_4_year_selection.csv נשמר")
print("\n")

print("7.5 סינון לפי תנאי תאריך:")
df_ts['is_weekend'] = df_ts.index.dayofweek >= 5
weekend_data = df_ts[df_ts['is_weekend']]
print("נתונים של סופי שבוע:")
print(weekend_data.head())
print("\n")

# שמירה ל-CSV
weekend_data.to_csv('csv/datetime/7_5_weekend_filter.csv', index=True)
print("csv/datetime/7_5_weekend_filter.csv נשמר")
print("\n")

print("7.6 סינון לפי חודש ספציפי:")
january_data = df_ts[df_ts.index.month == 1]
print("נתונים של ינואר:")
print(january_data.head())
print("\n")

# שמירה ל-CSV
january_data.to_csv('csv/datetime/7_6_month_filter.csv', index=True)
print("csv/datetime/7_6_month_filter.csv נשמר")
print("\n")

# ============================================================================
# חלק 8: Resampling - דגימה מחדש
# ============================================================================
print("\n" + "=" * 80)
print("חלק 8: Resampling - דגימה מחדש")
print("=" * 80)

# יצירת נתונים לדוגמה
df_resample = pd.DataFrame({
    'sales': np.random.randint(1000, 5000, size=100),
    'customers': np.random.randint(50, 200, size=100)
}, index=pd.date_range('2024-01-01', periods=100, freq='D'))

print("\n8.1 DataFrame יומי:")
print(df_resample.head())
print(f"צורה: {df_resample.shape}")
print("\n")

# שמירה ל-CSV
df_resample.to_csv('csv/datetime/8_1_daily_dataframe.csv', index=True)
print("csv/datetime/8_1_daily_dataframe.csv נשמר")
print("\n")

print("8.2 Resampling - שבועי (W):")
weekly = df_resample.resample('W').sum()
print("df_resample.resample('W').sum():")
print(weekly.head())
print("\n")

# שמירה ל-CSV
weekly.to_csv('csv/datetime/8_2_resample_weekly.csv', index=True)
print("csv/datetime/8_2_resample_weekly.csv נשמר")
print("\n")

print("8.3 Resampling - חודשי (ME):")
monthly = df_resample.resample('ME').agg({
    'sales': ['sum', 'mean'],
    'customers': 'mean'
})
print("df_resample.resample('ME').agg(...):")
print(monthly.head())
print("\n")

# שמירה ל-CSV
monthly.to_csv('csv/datetime/8_3_resample_monthly.csv', index=True)
print("csv/datetime/8_3_resample_monthly.csv נשמר")
print("\n")

print("8.4 Resampling - רבעוני (QE):")
quarterly = df_resample.resample('QE').sum()
print("df_resample.resample('QE').sum():")
print(quarterly)
print("\n")

# שמירה ל-CSV
quarterly.to_csv('csv/datetime/8_4_resample_quarterly.csv', index=True)
print("csv/datetime/8_4_resample_quarterly.csv נשמר")
print("\n")

print("8.5 Resampling - שנתי (YE):")
yearly = df_resample.resample('YE').sum()
print("df_resample.resample('YE').sum():")
print(yearly)
print("\n")

# שמירה ל-CSV
yearly.to_csv('csv/datetime/8_5_resample_yearly.csv', index=True)
print("csv/datetime/8_5_resample_yearly.csv נשמר")
print("\n")

# ============================================================================
# חלק 9: Window calculations - חישובי חלון
# ============================================================================
print("\n" + "=" * 80)
print("חלק 9: Window calculations - חישובי חלון")
print("=" * 80)

print("\n9.1 Rolling window - חלון נע:")
df_window = df_resample.copy()
df_window['rolling_7d'] = df_window['sales'].rolling(window=7).mean()
df_window['rolling_30d'] = df_window['sales'].rolling(window=30).mean()

print("DataFrame עם ממוצע נע:")
print(df_window[['sales', 'rolling_7d', 'rolling_30d']].head(10))
print("\n")

# שמירה ל-CSV
df_window[['sales', 'rolling_7d', 'rolling_30d']].to_csv('csv/datetime/9_1_rolling_window.csv', index=True)
print("csv/datetime/9_1_rolling_window.csv נשמר")
print("\n")

print("9.2 Rolling window לפי זמן (7 ימים):")
df_window['rolling_7d_time'] = df_window['sales'].rolling('7D').mean()
print("df_window['sales'].rolling('7D').mean():")
print(df_window[['sales', 'rolling_7d_time']].head(10))
print("\n")

# שמירה ל-CSV
df_window[['sales', 'rolling_7d_time']].to_csv('csv/datetime/9_2_rolling_window_time.csv', index=True)
print("csv/datetime/9_2_rolling_window_time.csv נשמר")
print("\n")

print("9.3 Expanding window - חלון מתרחב:")
df_window['expanding_mean'] = df_window['sales'].expanding().mean()
df_window['cumulative_sum'] = df_window['sales'].expanding().sum()

print("DataFrame עם חלון מתרחב:")
print(df_window[['sales', 'expanding_mean', 'cumulative_sum']].head(10))
print("\n")

# שמירה ל-CSV
df_window[['sales', 'expanding_mean', 'cumulative_sum']].to_csv('csv/datetime/9_3_expanding_window.csv', index=True)
print("csv/datetime/9_3_expanding_window.csv נשמר")
print("\n")

print("9.4 Exponentially Weighted Moving (EWM):")
df_window['ewm'] = df_window['sales'].ewm(span=7).mean()
print("df_window['sales'].ewm(span=7).mean():")
print(df_window[['sales', 'ewm']].head(10))
print("\n")

# שמירה ל-CSV
df_window[['sales', 'ewm']].to_csv('csv/datetime/9_4_ewm.csv', index=True)
print("csv/datetime/9_4_ewm.csv נשמר")
print("\n")

# ============================================================================
# חלק 10: חישוב שינויים לאורך זמן
# ============================================================================
print("\n" + "=" * 80)
print("חלק 10: חישוב שינויים לאורך זמן")
print("=" * 80)

print("\n10.1 diff() - הפרש מהשורה הקודמת:")
df_changes = df_resample.copy()
df_changes['daily_change'] = df_changes['sales'].diff()
df_changes['weekly_change'] = df_changes['sales'].diff(7)

print("DataFrame עם חישוב שינויים:")
print(df_changes[['sales', 'daily_change', 'weekly_change']].head(10))
print("\n")

# שמירה ל-CSV
df_changes[['sales', 'daily_change', 'weekly_change']].to_csv('csv/datetime/10_1_diff.csv', index=True)
print("csv/datetime/10_1_diff.csv נשמר")
print("\n")

print("10.2 pct_change() - שינוי באחוזים:")
df_changes['pct_change'] = df_changes['sales'].pct_change()
df_changes['pct_change_7d'] = df_changes['sales'].pct_change(7)

print("DataFrame עם שינוי באחוזים:")
print(df_changes[['sales', 'pct_change', 'pct_change_7d']].head(10))
print("\n")

# שמירה ל-CSV
df_changes[['sales', 'pct_change', 'pct_change_7d']].to_csv('csv/datetime/10_2_pct_change.csv', index=True)
print("csv/datetime/10_2_pct_change.csv נשמר")
print("\n")

print("10.3 shift() - הזזה של הנתונים:")
df_changes['shift_1'] = df_changes['sales'].shift(1)  # הזזה ימינה (ערך קודם)
df_changes['shift_-1'] = df_changes['sales'].shift(-1)  # הזזה שמאלה (ערך הבא)

print("DataFrame עם shift:")
print(df_changes[['sales', 'shift_1', 'shift_-1']].head(10))
print("\n")

# שמירה ל-CSV
df_changes[['sales', 'shift_1', 'shift_-1']].to_csv('csv/datetime/10_3_shift.csv', index=True)
print("csv/datetime/10_3_shift.csv נשמר")
print("\n")

# ============================================================================
# חלק 11: דוגמאות מעשיות
# ============================================================================
print("\n" + "=" * 80)
print("חלק 11: דוגמאות מעשיות")
print("=" * 80)

# יצירת נתוני מכירות
sales_data = {
    'date': pd.date_range('2024-01-01', periods=90, freq='D'),
    'sales': np.random.randint(1000, 5000, size=90),
    'region': np.random.choice(['North', 'South', 'East', 'West'], size=90)
}

sales_df = pd.DataFrame(sales_data)

print("\n11.1 DataFrame מכירות:")
print(sales_df.head())
print("\n")

# שמירה ל-CSV
sales_df.to_csv('csv/datetime/11_1_sales_dataframe.csv', index=False)
print("csv/datetime/11_1_sales_dataframe.csv נשמר")
print("\n")

print("11.2 הוספת עמודות תאריך:")
sales_df = sales_df.assign(
    year=sales_df['date'].dt.year,
    month=sales_df['date'].dt.month,
    month_name=sales_df['date'].dt.month_name(),
    day_of_week=sales_df['date'].dt.day_name(),
    is_weekend=sales_df['date'].dt.dayofweek >= 5,
    quarter=sales_df['date'].dt.quarter
)

print("DataFrame עם עמודות תאריך:")
print(sales_df[['date', 'sales', 'year', 'month', 'month_name', 
                 'day_of_week', 'is_weekend', 'quarter']].head(10))
print("\n")

# שמירה ל-CSV
sales_df[['date', 'sales', 'year', 'month', 'month_name', 
          'day_of_week', 'is_weekend', 'quarter']].to_csv('csv/datetime/11_2_sales_with_date_columns.csv', index=False)
print("csv/datetime/11_2_sales_with_date_columns.csv נשמר")
print("\n")

print("11.3 מכירות ממוצעות לפי חודש:")
monthly_sales = sales_df.groupby('month')['sales'].mean()
print(monthly_sales)
print("\n")

# שמירה ל-CSV
monthly_sales.to_csv('csv/datetime/11_3_monthly_sales_avg.csv', index=True)
print("csv/datetime/11_3_monthly_sales_avg.csv נשמר")
print("\n")

print("11.4 מכירות לפי יום בשבוע:")
daily_sales = sales_df.groupby('day_of_week')['sales'].mean().sort_values(ascending=False)
print(daily_sales)
print("\n")

# שמירה ל-CSV
daily_sales.to_csv('csv/datetime/11_4_daily_sales_avg.csv', index=True)
print("csv/datetime/11_4_daily_sales_avg.csv נשמר")
print("\n")

print("11.5 השוואה בין סופי שבוע לימי חול:")
weekend_vs_weekday = sales_df.groupby('is_weekend')['sales'].agg(['mean', 'sum', 'count'])
print(weekend_vs_weekday)
print("\n")

# שמירה ל-CSV
weekend_vs_weekday.to_csv('csv/datetime/11_5_weekend_vs_weekday.csv', index=True)
print("csv/datetime/11_5_weekend_vs_weekday.csv נשמר")
print("\n")

print("11.6 מכירות מצטברות לפי חודש:")
sales_df_sorted = sales_df.sort_values('date')
sales_df_sorted['cumulative_sales'] = sales_df_sorted.groupby('month')['sales'].cumsum()
print(sales_df_sorted[['date', 'month', 'sales', 'cumulative_sales']].head(15))
print("\n")

# שמירה ל-CSV
sales_df_sorted[['date', 'month', 'sales', 'cumulative_sales']].to_csv('csv/datetime/11_6_cumulative_sales.csv', index=False)
print("csv/datetime/11_6_cumulative_sales.csv נשמר")
print("\n")

# ============================================================================
# חלק 12: טיפים וטריקים
# ============================================================================
print("\n" + "=" * 80)
print("חלק 12: טיפים וטריקים")
print("=" * 80)

print("\n12.1 מציאת היום הראשון והאחרון של חודש:")
dates_example = pd.date_range('2024-01-01', periods=90, freq='D')
first_of_month = dates_example.to_series().groupby(dates_example.to_series().dt.to_period('M')).first()
last_of_month = dates_example.to_series().groupby(dates_example.to_series().dt.to_period('M')).last()

print("ימים ראשונים של חודש:")
print(first_of_month.head())
print("\n")

# שמירה ל-CSV
first_of_month.to_csv('csv/datetime/12_1_first_of_month.csv', index=True)
print("csv/datetime/12_1_first_of_month.csv נשמר")
print("\n")

print("ימים אחרונים של חודש:")
print(last_of_month.head())
print("\n")

# שמירה ל-CSV
last_of_month.to_csv('csv/datetime/12_1_last_of_month.csv', index=True)
print("csv/datetime/12_1_last_of_month.csv נשמר")
print("\n")

print("12.2 חישוב מספר ימים בין תאריכים:")
date1 = pd.Timestamp('2024-01-15')
date2 = pd.Timestamp('2024-02-20')
days_between = (date2 - date1).days
print(f"מספר ימים בין {date1.date()} ל-{date2.date()}: {days_between}")
print("\n")

# שמירה ל-CSV
days_between_df = pd.DataFrame({
    'date1': [date1],
    'date2': [date2],
    'days_between': [days_between]
})
days_between_df.to_csv('csv/datetime/12_2_days_between.csv', index=False)
print("csv/datetime/12_2_days_between.csv נשמר")
print("\n")

print("12.3 יצירת טווח תאריכים עם skip:")
# דוגמה - רק ימי שני
mondays = pd.date_range('2024-01-01', periods=10, freq='W-MON')
print("ימי שני:")
print(mondays)
print("\n")

# שמירה ל-CSV
pd.Series(mondays, name='date').to_csv('csv/datetime/12_3_mondays.csv', index=False)
print("csv/datetime/12_3_mondays.csv נשמר")
print("\n")

print("12.4 חישוב גיל (בשנים):")
birth_dates = pd.Series([
    pd.Timestamp('1990-01-15'),
    pd.Timestamp('1985-05-20'),
    pd.Timestamp('1995-12-10')
])
today = pd.Timestamp('2024-01-01')
ages = (today - birth_dates).dt.days / 365.25
print("גילאים:")
print(ages)
print("\n")

# שמירה ל-CSV
ages_df = pd.DataFrame({
    'birth_date': birth_dates,
    'today': today,
    'age_years': ages
})
ages_df.to_csv('csv/datetime/12_4_age_calculation.csv', index=False)
print("csv/datetime/12_4_age_calculation.csv נשמר")
print("\n")

print("12.5 בדיקה אם תאריך הוא חג/סוף שבוע:")
dates_check = pd.date_range('2024-01-01', periods=7, freq='D')
dates_df = pd.DataFrame({'date': dates_check})
dates_df['is_weekend'] = dates_df['date'].dt.dayofweek >= 5
dates_df['day_name'] = dates_df['date'].dt.day_name()

print("בדיקת סופי שבוע:")
print(dates_df)
print("\n")

# שמירה ל-CSV
dates_df.to_csv('csv/datetime/12_5_weekend_check.csv', index=False)
print("csv/datetime/12_5_weekend_check.csv נשמר")
print("\n")

# ============================================================================
# סיכום
# ============================================================================
print("\n" + "=" * 80)
print("סיכום - נקודות חשובות")
print("=" * 80)
print("""
┌─────────────────────────────────────────────────────────────────────────┐
│ נקודות חשובות לזכור:                                                    │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│ יצירת תאריכים:                                                           │
│  • pd.Timestamp() - תאריך בודד                                           │
│  • pd.date_range() - טווח תאריכים                                       │
│  • pd.to_datetime() - המרת מחרוזות לתאריכים                            │
│                                                                          │
│ חילוץ חלקי תאריך:                                                       │
│  • .dt.year, .dt.month, .dt.day - שנה, חודש, יום                       │
│  • .dt.hour, .dt.minute, .dt.second - שעה, דקה, שנייה                   │
│  • .dt.dayofweek - יום בשבוע (0=Monday)                                 │
│  • .dt.day_name() - שם יום בשבוע                                        │
│  • .dt.month_name() - שם חודש                                           │
│  • .dt.quarter - רבעון                                                  │
│                                                                          │
│ פורמט תאריכים:                                                           │
│  • .dt.strftime() - המרה למחרוזת עם פורמט                               │
│  • '%Y-%m-%d' - פורמט סטנדרטי                                           │
│                                                                          │
│ חישובי זמן:                                                              │
│  • pd.Timedelta() - יצירת הפרש זמן                                       │
│  • diff() - הפרש מהשורה הקודמת                                          │
│  • pct_change() - שינוי באחוזים                                         │
│  • shift() - הזזה של נתונים                                             │
│                                                                          │
│ Timezone:                                                                │
│  • tz='UTC' - יצירת תאריך עם timezone                                   │
│  • tz_convert() - המרת timezone                                         │
│  • tz_localize() - הוספת timezone                                       │
│                                                                          │
│ Resampling:                                                              │
│  • resample('D') - יומי                                                  │
│  • resample('W') - שבועי                                                 │
│  • resample('ME') - חודשי (סוף חודש) - מומלץ להשתמש ב-ME במקום M        │
│  • resample('QE') - רבעוני (סוף רבעון) - מומלץ להשתמש ב-QE במקום Q      │
│  • resample('YE') - שנתי (סוף שנה) - מומלץ להשתמש ב-YE במקום Y         │
│                                                                          │
│ Window calculations:                                                     │
│  • rolling() - חלון נע                                                   │
│  • expanding() - חלון מתרחב                                             │
│  • ewm() - Exponentially Weighted Moving                                │
│                                                                          │
│ בחירה לפי תאריכים:                                                       │
│  • df['2024-01-01':'2024-01-31'] - טווח תאריכים                        │
│  • df['2024-01'] - חודש ספציפי                                          │
│  • df['2024'] - שנה ספציפית                                             │
│  • between_time() - טווח שעות                                           │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ דוגמאות Date and Time Manipulation הושלמו! 🎉")
print("=" * 80)

