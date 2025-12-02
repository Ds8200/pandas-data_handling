"""
============================================================================
דוגמאות מקיפות ליצירת Series ו-DataFrame ב-pandas
============================================================================
קובץ זה מדגים את כל הדרכים ליצור Series ו-DataFrame:
- יצירת Series ממגוון מקורות
- יצירת DataFrame ממגוון מקורות
- יצירה עם אינדקס מותאם
- יצירה עם סוגי נתונים שונים
============================================================================
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

# יצירת תיקיית csv/series_dataframe אם היא לא קיימת
os.makedirs('csv/series_dataframe', exist_ok=True)

# ============================================================================
# חלק 1: יצירת Series - מבוא
# ============================================================================
print("=" * 80)
print("חלק 1: יצירת Series - מבוא")
print("=" * 80)

print("\n📝 מה זה Series?")
print("Series הוא מבנה נתונים חד-ממדי ב-Pandas, דומה לרשימה או למערך")
print("אבל עם אינדקס מותאם אישית ויכולות נוספות")
print("\n")

# ============================================================================
# חלק 2: יצירת Series מרשימה
# ============================================================================
print("=" * 80)
print("חלק 2: יצירת Series מרשימה")
print("=" * 80)

print("\n2.1 Series מרשימה פשוטה:")
data = [10, 20, 30, 40, 50]
series1 = pd.Series(data)
print(series1)
print("\n")

# שמירה ל-CSV
series1.to_csv('csv/series_dataframe/2_1_series_from_list.csv', index=True)
print("csv/series_dataframe/2_1_series_from_list.csv נשמר")
print("\n")

print("2.2 Series מרשימה עם שם:")
series2 = pd.Series([1, 2, 3, 4, 5], name='numbers')
print(series2)
print(f"שם ה-Series: {series2.name}")
print("\n")

# שמירה ל-CSV
series2.to_csv('csv/series_dataframe/2_2_series_with_name.csv', index=True)
print("csv/series_dataframe/2_2_series_with_name.csv נשמר")
print("\n")

print("2.3 Series עם אינדקס מותאם:")
series3 = pd.Series([100, 200, 300], index=['a', 'b', 'c'], name='values')
print(series3)
print("\n")

# שמירה ל-CSV
series3.to_csv('csv/series_dataframe/2_3_series_custom_index.csv', index=True)
print("csv/series_dataframe/2_3_series_custom_index.csv נשמר")
print("\n")

print("2.4 Series עם מחרוזות:")
series4 = pd.Series(['Dan', 'Avi', 'Yael', 'Moshe'], name='names')
print(series4)
print("\n")

# שמירה ל-CSV
series4.to_csv('csv/series_dataframe/2_4_series_strings.csv', index=True)
print("csv/series_dataframe/2_4_series_strings.csv נשמר")
print("\n")

# ============================================================================
# חלק 3: יצירת Series מ-Dictionary
# ============================================================================
print("=" * 80)
print("חלק 3: יצירת Series מ-Dictionary")
print("=" * 80)

print("\n3.1 Series מ-Dictionary - המפתחות הופכים לאינדקס:")
data_dict = {'Tel Aviv': 500000, 'Jerusalem': 900000, 'Haifa': 280000, 'Beer Sheva': 210000}
series5 = pd.Series(data_dict, name='population')
print(series5)
print("\n")

# שמירה ל-CSV
series5.to_csv('csv/series_dataframe/3_1_series_from_dict.csv', index=True)
print("csv/series_dataframe/3_1_series_from_dict.csv נשמר")
print("\n")

print("3.2 Series מ-Dictionary עם סדר מותאם:")
cities = ['Tel Aviv', 'Jerusalem', 'Haifa', 'Beer Sheva', 'Eilat']
population_dict = {'Tel Aviv': 500000, 'Jerusalem': 900000, 'Haifa': 280000}
series6 = pd.Series(population_dict, index=cities, name='population')
print(series6)
print("\n")

# שמירה ל-CSV
series6.to_csv('csv/series_dataframe/3_2_series_dict_custom_order.csv', index=True)
print("csv/series_dataframe/3_2_series_dict_custom_order.csv נשמר")
print("\n")

# ============================================================================
# חלק 4: יצירת Series מ-NumPy Array
# ============================================================================
print("=" * 80)
print("חלק 4: יצירת Series מ-NumPy Array")
print("=" * 80)

print("\n4.1 Series מ-NumPy Array:")
arr = np.array([1, 2, 3, 4, 5])
series7 = pd.Series(arr, name='numpy_array')
print(series7)
print(f"סוג הנתונים: {series7.dtype}")
print("\n")

# שמירה ל-CSV
series7.to_csv('csv/series_dataframe/4_1_series_from_numpy.csv', index=True)
print("csv/series_dataframe/4_1_series_from_numpy.csv נשמר")
print("\n")

print("4.2 Series מ-NumPy Array עם אינדקס:")
arr2 = np.array([10, 20, 30, 40])
series8 = pd.Series(arr2, index=['x', 'y', 'z', 'w'], name='values')
print(series8)
print("\n")

# שמירה ל-CSV
series8.to_csv('csv/series_dataframe/4_2_series_numpy_custom_index.csv', index=True)
print("csv/series_dataframe/4_2_series_numpy_custom_index.csv נשמר")
print("\n")

# ============================================================================
# חלק 5: יצירת Series עם ערכים קבועים
# ============================================================================
print("=" * 80)
print("חלק 5: יצירת Series עם ערכים קבועים")
print("=" * 80)

print("\n5.1 Series עם ערך קבוע:")
series9 = pd.Series(5, index=['a', 'b', 'c', 'd'], name='constant')
print(series9)
print("\n")

# שמירה ל-CSV
series9.to_csv('csv/series_dataframe/5_1_series_constant.csv', index=True)
print("csv/series_dataframe/5_1_series_constant.csv נשמר")
print("\n")

print("5.2 Series עם NaN (ערכים חסרים):")
series10 = pd.Series([1, None, 3, None, 5], name='with_nan')
print(series10)
print(f"מספר ערכים חסרים: {series10.isna().sum()}")
print("\n")

# שמירה ל-CSV
series10.to_csv('csv/series_dataframe/5_2_series_with_nan.csv', index=True)
print("csv/series_dataframe/5_2_series_with_nan.csv נשמר")
print("\n")

# ============================================================================
# חלק 6: יצירת DataFrame - מבוא
# ============================================================================
print("=" * 80)
print("חלק 6: יצירת DataFrame - מבוא")
print("=" * 80)

print("\n📝 מה זה DataFrame?")
print("DataFrame הוא מבנה נתונים דו-ממדי ב-Pandas, דומה לטבלה או לגיליון אלקטרוני")
print("מורכב מעמודות (Columns) ושורות (Rows)")
print("\n")

# ============================================================================
# חלק 7: יצירת DataFrame מ-Dictionary
# ============================================================================
print("=" * 80)
print("חלק 7: יצירת DataFrame מ-Dictionary")
print("=" * 80)

print("\n7.1 DataFrame מ-Dictionary - כל מפתח הופך לעמודה:")
data_dict1 = {
    'name': ['Dan', 'Avi', 'Yael', 'Moshe'],
    'age': [25, 30, 22, 35],
    'city': ['Tel Aviv', 'Jerusalem', 'Haifa', 'Tel Aviv']
}
df1 = pd.DataFrame(data_dict1)
print(df1)
print("\n")

# שמירה ל-CSV
df1.to_csv('csv/series_dataframe/7_1_dataframe_from_dict.csv', index=False)
print("csv/series_dataframe/7_1_dataframe_from_dict.csv נשמר")
print("\n")

print("7.2 DataFrame עם אינדקס מותאם:")
df2 = pd.DataFrame(data_dict1, index=['emp1', 'emp2', 'emp3', 'emp4'])
print(df2)
print("\n")

# שמירה ל-CSV
df2.to_csv('csv/series_dataframe/7_2_dataframe_custom_index.csv', index=True)
print("csv/series_dataframe/7_2_dataframe_custom_index.csv נשמר")
print("\n")

print("7.3 DataFrame עם עמודות מסוימות בלבד:")
df3 = pd.DataFrame(data_dict1, columns=['name', 'age'])
print(df3)
print("\n")

# שמירה ל-CSV
df3.to_csv('csv/series_dataframe/7_3_dataframe_selected_columns.csv', index=False)
print("csv/series_dataframe/7_3_dataframe_selected_columns.csv נשמר")
print("\n")

# ============================================================================
# חלק 8: יצירת DataFrame מרשימת Dictionaries
# ============================================================================
print("=" * 80)
print("חלק 8: יצירת DataFrame מרשימת Dictionaries")
print("=" * 80)

print("\n8.1 DataFrame מרשימת Dictionaries - כל dictionary הוא שורה:")
list_of_dicts = [
    {'name': 'Dan', 'age': 25, 'salary': 5000},
    {'name': 'Avi', 'age': 30, 'salary': 7000},
    {'name': 'Yael', 'age': 22, 'salary': 4500},
    {'name': 'Moshe', 'age': 35, 'salary': 9000}
]
df4 = pd.DataFrame(list_of_dicts)
print(df4)
print("\n")

# שמירה ל-CSV
df4.to_csv('csv/series_dataframe/8_1_dataframe_from_list_dicts.csv', index=False)
print("csv/series_dataframe/8_1_dataframe_from_list_dicts.csv נשמר")
print("\n")

print("8.2 DataFrame עם אינדקס מותאם:")
df5 = pd.DataFrame(list_of_dicts, index=['E001', 'E002', 'E003', 'E004'])
print(df5)
print("\n")

# שמירה ל-CSV
df5.to_csv('csv/series_dataframe/8_2_dataframe_list_dicts_index.csv', index=True)
print("csv/series_dataframe/8_2_dataframe_list_dicts_index.csv נשמר")
print("\n")

# ============================================================================
# חלק 9: יצירת DataFrame מרשימת רשימות
# ============================================================================
print("=" * 80)
print("חלק 9: יצירת DataFrame מרשימת רשימות")
print("=" * 80)

print("\n9.1 DataFrame מרשימת רשימות - עם שמות עמודות:")
data_list = [
    ['Dan', 25, 5000],
    ['Avi', 30, 7000],
    ['Yael', 22, 4500],
    ['Moshe', 35, 9000]
]
df6 = pd.DataFrame(data_list, columns=['name', 'age', 'salary'])
print(df6)
print("\n")

# שמירה ל-CSV
df6.to_csv('csv/series_dataframe/9_1_dataframe_from_list_lists.csv', index=False)
print("csv/series_dataframe/9_1_dataframe_from_list_lists.csv נשמר")
print("\n")

print("9.2 DataFrame עם אינדקס מותאם:")
df7 = pd.DataFrame(data_list, columns=['name', 'age', 'salary'], index=['R1', 'R2', 'R3', 'R4'])
print(df7)
print("\n")

# שמירה ל-CSV
df7.to_csv('csv/series_dataframe/9_2_dataframe_list_lists_index.csv', index=True)
print("csv/series_dataframe/9_2_dataframe_list_lists_index.csv נשמר")
print("\n")

# ============================================================================
# חלק 10: יצירת DataFrame מ-NumPy Array
# ============================================================================
print("=" * 80)
print("חלק 10: יצירת DataFrame מ-NumPy Array")
print("=" * 80)

print("\n10.1 DataFrame מ-NumPy Array:")
arr_2d = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
df8 = pd.DataFrame(arr_2d, columns=['A', 'B', 'C'])
print(df8)
print("\n")

# שמירה ל-CSV
df8.to_csv('csv/series_dataframe/10_1_dataframe_from_numpy.csv', index=False)
print("csv/series_dataframe/10_1_dataframe_from_numpy.csv נשמר")
print("\n")

print("10.2 DataFrame עם אינדקס מותאם:")
df9 = pd.DataFrame(arr_2d, columns=['X', 'Y', 'Z'], index=['row1', 'row2', 'row3'])
print(df9)
print("\n")

# שמירה ל-CSV
df9.to_csv('csv/series_dataframe/10_2_dataframe_numpy_index.csv', index=True)
print("csv/series_dataframe/10_2_dataframe_numpy_index.csv נשמר")
print("\n")

# ============================================================================
# חלק 11: יצירת DataFrame מ-Series
# ============================================================================
print("=" * 80)
print("חלק 11: יצירת DataFrame מ-Series")
print("=" * 80)

print("\n11.1 DataFrame מכמה Series - כל Series הופך לעמודה:")
series_name = pd.Series(['Dan', 'Avi', 'Yael'], name='name')
series_age = pd.Series([25, 30, 22], name='age')
series_city = pd.Series(['Tel Aviv', 'Jerusalem', 'Haifa'], name='city')

df10 = pd.DataFrame({
    'name': series_name,
    'age': series_age,
    'city': series_city
})
print(df10)
print("\n")

# שמירה ל-CSV
df10.to_csv('csv/series_dataframe/11_1_dataframe_from_series.csv', index=False)
print("csv/series_dataframe/11_1_dataframe_from_series.csv נשמר")
print("\n")

print("11.2 DataFrame מ-Series בודד:")
series_single = pd.Series([10, 20, 30, 40], name='values')
df11 = pd.DataFrame(series_single)
print(df11)
print("\n")

# שמירה ל-CSV
df11.to_csv('csv/series_dataframe/11_2_dataframe_single_series.csv', index=False)
print("csv/series_dataframe/11_2_dataframe_single_series.csv נשמר")
print("\n")

# ============================================================================
# חלק 12: יצירת DataFrame ריק
# ============================================================================
print("=" * 80)
print("חלק 12: יצירת DataFrame ריק")
print("=" * 80)

print("\n12.1 DataFrame ריק עם עמודות מוגדרות:")
df_empty = pd.DataFrame(columns=['name', 'age', 'city'])
print(df_empty)
print(f"צורה: {df_empty.shape}")
print("\n")

# שמירה ל-CSV
df_empty.to_csv('csv/series_dataframe/12_1_dataframe_empty.csv', index=False)
print("csv/series_dataframe/12_1_dataframe_empty.csv נשמר")
print("\n")

print("12.2 DataFrame ריק עם אינדקס מוגדר:")
df_empty2 = pd.DataFrame(index=['row1', 'row2', 'row3'], columns=['A', 'B'])
print(df_empty2)
print("\n")

# שמירה ל-CSV
df_empty2.to_csv('csv/series_dataframe/12_2_dataframe_empty_index.csv', index=True)
print("csv/series_dataframe/12_2_dataframe_empty_index.csv נשמר")
print("\n")

# ============================================================================
# חלק 13: יצירת DataFrame עם ערכים קבועים
# ============================================================================
print("=" * 80)
print("חלק 13: יצירת DataFrame עם ערכים קבועים")
print("=" * 80)

print("\n13.1 DataFrame עם ערך קבוע אחד:")
df_const = pd.DataFrame(0, index=['a', 'b', 'c'], columns=['X', 'Y', 'Z'])
print(df_const)
print("\n")

# שמירה ל-CSV
df_const.to_csv('csv/series_dataframe/13_1_dataframe_constant.csv', index=True)
print("csv/series_dataframe/13_1_dataframe_constant.csv נשמר")
print("\n")

print("13.2 DataFrame עם NaN (ערכים חסרים):")
df_nan = pd.DataFrame(index=['row1', 'row2', 'row3'], columns=['col1', 'col2', 'col3'])
print(df_nan)
print("\n")

# שמירה ל-CSV
df_nan.to_csv('csv/series_dataframe/13_2_dataframe_nan.csv', index=True)
print("csv/series_dataframe/13_2_dataframe_nan.csv נשמר")
print("\n")

# ============================================================================
# חלק 14: יצירת DataFrame עם סוגי נתונים שונים
# ============================================================================
print("=" * 80)
print("חלק 14: יצירת DataFrame עם סוגי נתונים שונים")
print("=" * 80)

print("\n14.1 DataFrame עם מספרים ומחרוזות:")
df_mixed = pd.DataFrame({
    'id': [1, 2, 3, 4],
    'name': ['Dan', 'Avi', 'Yael', 'Moshe'],
    'age': [25, 30, 22, 35],
    'salary': [5000.5, 7000.0, 4500.75, 9000.0],
    'active': [True, True, False, True]
})
print(df_mixed)
print(f"\nסוגי נתונים:")
print(df_mixed.dtypes)
print("\n")

# שמירה ל-CSV
df_mixed.to_csv('csv/series_dataframe/14_1_dataframe_mixed_types.csv', index=False)
print("csv/series_dataframe/14_1_dataframe_mixed_types.csv נשמר")
print("\n")

print("14.2 DataFrame עם תאריכים:")
dates = pd.date_range('2024-01-01', periods=4, freq='D')
df_dates = pd.DataFrame({
    'date': dates,
    'value': [10, 20, 30, 40],
    'name': ['A', 'B', 'C', 'D']
})
print(df_dates)
print("\n")

# שמירה ל-CSV
df_dates.to_csv('csv/series_dataframe/14_2_dataframe_with_dates.csv', index=False)
print("csv/series_dataframe/14_2_dataframe_with_dates.csv נשמר")
print("\n")

# ============================================================================
# חלק 15: דוגמאות מעשיות
# ============================================================================
print("=" * 80)
print("חלק 15: דוגמאות מעשיות")
print("=" * 80)

print("\n15.1 יצירת טבלת עובדים:")
employees = pd.DataFrame({
    'employee_id': [101, 102, 103, 104, 105],
    'name': ['Dan', 'Avi', 'Yael', 'Moshe', 'Noam'],
    'department': ['IT', 'HR', 'IT', 'Marketing', 'HR'],
    'salary': [5000, 7000, 4500, 9000, 6000],
    'hire_date': pd.date_range('2020-01-01', periods=5, freq='ME')
})
print(employees)
print("\n")

# שמירה ל-CSV
employees.to_csv('csv/series_dataframe/15_1_employees_table.csv', index=False)
print("csv/series_dataframe/15_1_employees_table.csv נשמר")
print("\n")

print("15.2 יצירת טבלת מכירות:")
sales = pd.DataFrame({
    'product': ['Product A', 'Product B', 'Product C'] * 3,
    'month': ['Jan', 'Jan', 'Jan', 'Feb', 'Feb', 'Feb', 'Mar', 'Mar', 'Mar'],
    'sales': [100, 200, 150, 120, 180, 160, 110, 190, 170],
    'revenue': [1000, 2000, 1500, 1200, 1800, 1600, 1100, 1900, 1700]
})
print(sales)
print("\n")

# שמירה ל-CSV
sales.to_csv('csv/series_dataframe/15_2_sales_table.csv', index=False)
print("csv/series_dataframe/15_2_sales_table.csv נשמר")
print("\n")

print("15.3 יצירת Series של ציונים:")
grades = pd.Series([85, 90, 88, 92, 87], 
                   index=['Math', 'English', 'Science', 'History', 'Art'],
                   name='grades')
print(grades)
print(f"\nממוצע: {grades.mean():.2f}")
print(f"מקסימום: {grades.max()}")
print(f"מינימום: {grades.min()}")
print("\n")

# שמירה ל-CSV
grades.to_csv('csv/series_dataframe/15_3_grades_series.csv', index=True)
print("csv/series_dataframe/15_3_grades_series.csv נשמר")
print("\n")

# ============================================================================
# חלק 16: גישה לנתונים ב-Series ו-DataFrame
# ============================================================================
print("=" * 80)
print("חלק 16: גישה לנתונים ב-Series ו-DataFrame")
print("=" * 80)

print("\n16.1 גישה לנתונים ב-Series:")
sample_series = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])
print("Series מלא:")
print(sample_series)
print(f"\nערך באינדקס 'b': {sample_series['b']}")
print(f"ערך באינדקס 0 (iloc): {sample_series.iloc[0]}")
print(f"ערכים מ-b עד d:")
print(sample_series['b':'d'])
print("\n")

print("16.2 גישה לנתונים ב-DataFrame:")
sample_df = pd.DataFrame({
    'name': ['Dan', 'Avi', 'Yael'],
    'age': [25, 30, 22],
    'city': ['Tel Aviv', 'Jerusalem', 'Haifa']
})
print("DataFrame מלא:")
print(sample_df)
print(f"\nעמודה 'name':")
print(sample_df['name'])
print(f"\nשורה ראשונה (iloc):")
print(sample_df.iloc[0])
print(f"\nערך ספציפי (שורה 0, עמודה 'age'): {sample_df.iloc[0]['age']}")
print("\n")

# שמירה ל-CSV
sample_df.to_csv('csv/series_dataframe/16_2_dataframe_access_example.csv', index=False)
print("csv/series_dataframe/16_2_dataframe_access_example.csv נשמר")
print("\n")

# ============================================================================
# חלק 17: תכונות בסיסיות של Series ו-DataFrame
# ============================================================================
print("=" * 80)
print("חלק 17: תכונות בסיסיות של Series ו-DataFrame")
print("=" * 80)

print("\n17.1 תכונות Series:")
demo_series = pd.Series([1, 2, 3, 4, 5], name='numbers')
print(f"צורה (shape): {demo_series.shape}")
print(f"גודל (size): {demo_series.size}")
print(f"מספר ממדים (ndim): {demo_series.ndim}")
print(f"סוגי נתונים (dtype): {demo_series.dtype}")
print(f"שם: {demo_series.name}")
print(f"אינדקס: {demo_series.index.tolist()}")
print("\n")

print("17.2 תכונות DataFrame:")
demo_df = pd.DataFrame({
    'A': [1, 2, 3],
    'B': [4, 5, 6],
    'C': [7, 8, 9]
})
print(f"צורה (shape): {demo_df.shape}")
print(f"גודל (size): {demo_df.size}")
print(f"מספר ממדים (ndim): {demo_df.ndim}")
print(f"עמודות: {demo_df.columns.tolist()}")
print(f"אינדקס: {demo_df.index.tolist()}")
print(f"\nסוגי נתונים:")
print(demo_df.dtypes)
print("\n")

# שמירה ל-CSV
demo_df.to_csv('csv/series_dataframe/17_2_dataframe_properties.csv', index=False)
print("csv/series_dataframe/17_2_dataframe_properties.csv נשמר")
print("\n")

# ============================================================================
# סיכום
# ============================================================================
print("=" * 80)
print("סיכום - יצירת Series ו-DataFrame")
print("=" * 80)

print("""
┌─────────────────────────────────────────────────────────────────────────┐
│ מתי להשתמש ב-Series ומתי ב-DataFrame:                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│ 📊 SERIES:                                                               │
│    ✅ כשצריך מבנה חד-ממדי (עמודה אחת)                                 │
│    ✅ כשעובדים עם נתונים פשוטים (רשימה של ערכים)                       │
│    ✅ כשצריך אינדקס מותאם אישית                                        │
│    ✅ לעבודה עם time series פשוטים                                       │
│                                                                          │
│ 📋 DATAFRAME:                                                            │
│    ✅ כשצריך מבנה דו-ממדי (טבלה)                                       │
│    ✅ כשעובדים עם מספר עמודות                                           │
│    ✅ לעבודה עם נתונים מורכבים                                          │
│    ✅ לעבודה עם time series מורכבים                                      │
│                                                                          │
│ 📝 מקורות נפוצים ליצירה:                                                │
│    • רשימות (Lists)                                                     │
│    • Dictionaries                                                        │
│    • NumPy Arrays                                                        │
│    • קבצי CSV/Excel                                                      │
│    • מסדי נתונים                                                         │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ דוגמאות יצירת Series ו-DataFrame הושלמו! 🎉")
print("=" * 80)

