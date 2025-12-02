"""
============================================================================
דוגמאות מקיפות לשימוש ב-apply ב-pandas
============================================================================
קובץ זה מדגים את כל הדרכים להשתמש ב-apply:
- apply על Series
- apply על DataFrame (על שורות או עמודות)
- apply עם lambda functions
- apply עם פונקציות מותאמות אישית
- השוואה בין apply, map, applymap
============================================================================
"""

import pandas as pd
import numpy as np
import os

# יצירת תיקיית csv/applay אם היא לא קיימת
os.makedirs('csv/applay', exist_ok=True)

# ============================================================================
# חלק 1: apply על Series
# ============================================================================
print("=" * 80)
print("חלק 1: apply על Series")
print("=" * 80)

# יצירת Series לדוגמה
data = pd.Series([1, 2, 3, 4, 5, 10, 15, 20], name="numbers")

print("\n1.1 Series התחלתי:")
print(data)
print("\n")

# שמירה ל-CSV
data.to_csv('csv/applay/1_1_series_initial.csv', index=True)
print("csv/applay/1_1_series_initial.csv נשמר")
print("\n")

print("1.2 apply עם lambda - הכפלה ב-2:")
result = data.apply(lambda x: x * 2)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/1_2_apply_lambda_multiply.csv', index=True)
print("csv/applay/1_2_apply_lambda_multiply.csv נשמר")
print("\n")

print("1.3 apply עם פונקציה מותאמת אישית - בדיקה אם מספר זוגי:")
def is_even(x):
    return x % 2 == 0

result = data.apply(is_even)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/1_3_apply_is_even.csv', index=True)
print("csv/applay/1_3_apply_is_even.csv נשמר")
print("\n")

print("1.4 apply עם פונקציה מותאמת אישית - חישוב ריבוע:")
def square(x):
    return x ** 2

result = data.apply(square)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/1_4_apply_square.csv', index=True)
print("csv/applay/1_4_apply_square.csv נשמר")
print("\n")

print("1.5 apply עם תנאים - קטגוריזציה:")
def categorize(x):
    if x < 5:
        return "קטן"
    elif x < 15:
        return "בינוני"
    else:
        return "גדול"

result = data.apply(categorize)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/1_5_apply_categorize.csv', index=True)
print("csv/applay/1_5_apply_categorize.csv נשמר")
print("\n")

# ============================================================================
# חלק 2: apply על DataFrame - על עמודות (axis=0 או axis='index')
# ============================================================================
print("\n" + "=" * 80)
print("חלק 2: apply על DataFrame - על עמודות (axis=0)")
print("=" * 80)

# יצירת DataFrame לדוגמה
df = pd.DataFrame({
    'name': ['Dan', 'Avi', 'Yael', 'Moshe', 'Noam'],
    'age': [25, 30, 22, 35, 28],
    'salary': [5000, 7000, 4500, 9000, 6000],
    'city': ['Tel Aviv', 'Jerusalem', 'Haifa', 'Tel Aviv', 'Jerusalem']
})

print("\n2.1 DataFrame התחלתי:")
print(df)
print("\n")

# שמירה ל-CSV
df.to_csv('csv/applay/2_1_dataframe_initial.csv', index=False)
print("csv/applay/2_1_dataframe_initial.csv נשמר")
print("\n")

print("2.2 apply על עמודות - חישוב ממוצע לכל עמודה מספרית:")
# apply על עמודות (ברירת מחדל) - מפעיל את הפונקציה על כל עמודה
numeric_cols = df.select_dtypes(include=[np.number])
result = numeric_cols.apply(np.mean)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/2_2_apply_mean_columns.csv', index=True)
print("csv/applay/2_2_apply_mean_columns.csv נשמר")
print("\n")

print("2.3 apply על עמודות - חישוב סכום לכל עמודה מספרית:")
result = numeric_cols.apply(np.sum)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/2_3_apply_sum_columns.csv', index=True)
print("csv/applay/2_3_apply_sum_columns.csv נשמר")
print("\n")

print("2.4 apply על עמודות - בדיקת סוג הנתונים בכל עמודה:")
result = df.apply(lambda col: col.dtype)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/2_4_apply_dtype_columns.csv', index=True)
print("csv/applay/2_4_apply_dtype_columns.csv נשמר")
print("\n")

print("2.5 apply על עמודות - ספירת ערכים לא-ריקים בכל עמודה:")
result = df.apply(lambda col: col.notna().sum())
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/2_5_apply_count_notna.csv', index=True)
print("csv/applay/2_5_apply_count_notna.csv נשמר")
print("\n")

# ============================================================================
# חלק 3: apply על DataFrame - על שורות (axis=1 או axis='columns')
# ============================================================================
print("\n" + "=" * 80)
print("חלק 3: apply על DataFrame - על שורות (axis=1)")
print("=" * 80)

print("\n3.1 apply על שורות - חישוב סכום הגיל והשכר לכל שורה:")
result = df[['age', 'salary']].apply(lambda row: row['age'] + row['salary'], axis=1)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/3_1_apply_row_sum.csv', index=True)
print("csv/applay/3_1_apply_row_sum.csv נשמר")
print("\n")

print("3.2 apply על שורות - יצירת מחרוזת מותאמת:")
def create_summary(row):
    return f"{row['name']} בן {row['age']} מ-{row['city']}"

result = df.apply(create_summary, axis=1)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/3_2_apply_create_summary.csv', index=True)
print("csv/applay/3_2_apply_create_summary.csv נשמר")
print("\n")

print("3.3 apply על שורות - קטגוריזציה לפי גיל ושכר:")
def categorize_person(row):
    if row['age'] < 25:
        return "צעיר"
    elif row['age'] < 30:
        return "בוגר"
    else:
        return "מבוגר"

result = df.apply(categorize_person, axis=1)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/3_3_apply_categorize_person.csv', index=True)
print("csv/applay/3_3_apply_categorize_person.csv נשמר")
print("\n")

print("3.4 apply על שורות - חישוב שכר שנתי:")
result = df.apply(lambda row: row['salary'] * 12, axis=1)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/3_4_apply_annual_salary.csv', index=True)
print("csv/applay/3_4_apply_annual_salary.csv נשמר")
print("\n")

print("3.5 apply על שורות - הוספת עמודה חדשה:")
df['annual_salary'] = df.apply(lambda row: row['salary'] * 12, axis=1)
print(df)
print("\n")

# שמירה ל-CSV
df.to_csv('csv/applay/3_5_apply_dataframe_with_annual_salary.csv', index=False)
print("csv/applay/3_5_apply_dataframe_with_annual_salary.csv נשמר")
print("\n")

# ============================================================================
# חלק 4: apply עם מספר פרמטרים
# ============================================================================
print("\n" + "=" * 80)
print("חלק 4: apply עם מספר פרמטרים")
print("=" * 80)

print("\n4.1 apply עם פרמטרים נוספים - חישוב עם קבוע:")
def multiply_by_factor(x, factor):
    return x * factor

result = df['salary'].apply(multiply_by_factor, factor=1.1)  # העלאה של 10%
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/4_1_apply_with_params.csv', index=True)
print("csv/applay/4_1_apply_with_params.csv נשמר")
print("\n")

print("4.2 apply עם מספר פרמטרים על שורות:")
def calculate_bonus(row, base_bonus, age_factor):
    return base_bonus + (row['age'] * age_factor)

result = df.apply(calculate_bonus, axis=1, base_bonus=1000, age_factor=50)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/4_2_apply_bonus_calculation.csv', index=True)
print("csv/applay/4_2_apply_bonus_calculation.csv נשמר")
print("\n")

# ============================================================================
# חלק 5: השוואה בין apply, map, applymap
# ============================================================================
print("\n" + "=" * 80)
print("חלק 5: השוואה בין apply, map, applymap")
print("=" * 80)

print("\n5.1 apply על Series - הכפלה ב-2:")
result_apply = df['age'].apply(lambda x: x * 2)
print("apply:", result_apply.tolist())
print("\n")

# שמירה ל-CSV
result_apply.to_csv('csv/applay/5_1_apply_comparison.csv', index=True)
print("csv/applay/5_1_apply_comparison.csv נשמר")
print("\n")

print("5.2 map על Series - הכפלה ב-2:")
result_map = df['age'].map(lambda x: x * 2)
print("map:", result_map.tolist())
print("\n")

# שמירה ל-CSV
result_map.to_csv('csv/applay/5_2_map_comparison.csv', index=True)
print("csv/applay/5_2_map_comparison.csv נשמר")
print("\n")

print("5.3 map על DataFrame - הכפלה ב-2 (רק על עמודות מספריות):")
numeric_df = df.select_dtypes(include=[np.number])
result_applymap = numeric_df.map(lambda x: x * 2)
print("map:")
print(result_applymap)
print("\n")

# שמירה ל-CSV
result_applymap.to_csv('csv/applay/5_3_map_comparison.csv', index=False)
print("csv/applay/5_3_map_comparison.csv נשמר")
print("\n")

print("📝 הסבר:")
print("""
- apply: עובד על Series ו-DataFrame, גמיש יותר
- map: עובד על Series ו-DataFrame, מהיר יותר (מומלץ להשתמש במקום applymap)
- applymap: deprecated - יש להשתמש ב-map במקום
""")

# ============================================================================
# חלק 6: דוגמאות מעשיות
# ============================================================================
print("\n" + "=" * 80)
print("חלק 6: דוגמאות מעשיות")
print("=" * 80)

# יצירת DataFrame מורכב יותר
employees = pd.DataFrame({
    'name': ['Dan', 'Avi', 'Yael', 'Moshe', 'Noam', 'Ella'],
    'age': [25, 30, 22, 35, 28, 32],
    'salary': [5000, 7000, 4500, 9000, 6000, 7500],
    'department': ['IT', 'HR', 'IT', 'Marketing', 'IT', 'HR'],
    'years_experience': [2, 5, 1, 10, 3, 7]
})

print("\n6.1 DataFrame עובדים:")
print(employees)
print("\n")

# שמירה ל-CSV
employees.to_csv('csv/applay/6_1_employees_initial.csv', index=False)
print("csv/applay/6_1_employees_initial.csv נשמר")
print("\n")

print("6.2 חישוב שכר כולל עם בונוס לפי מחלקה:")
def calculate_total_salary(row):
    base = row['salary']
    # בונוס לפי מחלקה
    if row['department'] == 'IT':
        bonus = base * 0.15
    elif row['department'] == 'HR':
        bonus = base * 0.10
    else:
        bonus = base * 0.05
    return base + bonus

employees['total_salary'] = employees.apply(calculate_total_salary, axis=1)
print(employees[['name', 'salary', 'department', 'total_salary']])
print("\n")

# שמירה ל-CSV
employees[['name', 'salary', 'department', 'total_salary']].to_csv('csv/applay/6_2_employees_total_salary.csv', index=False)
print("csv/applay/6_2_employees_total_salary.csv נשמר")
print("\n")

print("6.3 קטגוריזציה לפי ניסיון:")
def experience_level(row):
    years = row['years_experience']
    if years < 2:
        return "מתחיל"
    elif years < 5:
        return "בינוני"
    else:
        return "מנוסה"

employees['experience_level'] = employees.apply(experience_level, axis=1)
print(employees[['name', 'years_experience', 'experience_level']])
print("\n")

# שמירה ל-CSV
employees[['name', 'years_experience', 'experience_level']].to_csv('csv/applay/6_3_employees_experience_level.csv', index=False)
print("csv/applay/6_3_employees_experience_level.csv נשמר")
print("\n")

print("6.4 חישוב גיל ממוצע לפי מחלקה (apply על עמודות אחרי groupby):")
avg_age_by_dept = employees.groupby('department')['age'].apply(np.mean)
print(avg_age_by_dept)
print("\n")

# שמירה ל-CSV
avg_age_by_dept.to_csv('csv/applay/6_4_avg_age_by_department.csv', index=True)
print("csv/applay/6_4_avg_age_by_department.csv נשמר")
print("\n")

print("6.5 חישוב שכר ממוצע לפי מחלקה:")
avg_salary_by_dept = employees.groupby('department')['salary'].apply(np.mean)
print(avg_salary_by_dept)
print("\n")

# שמירה ל-CSV
avg_salary_by_dept.to_csv('csv/applay/6_5_avg_salary_by_department.csv', index=True)
print("csv/applay/6_5_avg_salary_by_department.csv נשמר")
print("\n")

print("6.6 יצירת ID ייחודי לכל עובד:")
def create_employee_id(row):
    dept_code = row['department'][:2].upper()
    age_code = str(row['age'])[-1]
    return f"{dept_code}{age_code}{row['name'][0]}"

employees['employee_id'] = employees.apply(create_employee_id, axis=1)
print(employees[['name', 'department', 'age', 'employee_id']])
print("\n")

# שמירה ל-CSV
employees[['name', 'department', 'age', 'employee_id']].to_csv('csv/applay/6_6_employees_with_id.csv', index=False)
print("csv/applay/6_6_employees_with_id.csv נשמר")
print("\n")

# שמירה ל-CSV
employees.to_csv('csv/applay/6_7_employees_complete.csv', index=False)
print("csv/applay/6_7_employees_complete.csv נשמר")
print("\n")

# ============================================================================
# חלק 7: apply עם תנאים מורכבים
# ============================================================================
print("\n" + "=" * 80)
print("חלק 7: apply עם תנאים מורכבים")
print("=" * 80)

print("\n7.1 חישוב העלאה בשכר לפי קריטריונים מרובים:")
def calculate_raise(row):
    base_salary = row['salary']
    years = row['years_experience']
    age = row['age']
    
    # העלאה לפי ניסיון
    if years >= 5:
        raise_pct = 0.15
    elif years >= 3:
        raise_pct = 0.10
    else:
        raise_pct = 0.05
    
    # בונוס נוסף לפי גיל (עובדים מבוגרים יותר)
    if age >= 30:
        raise_pct += 0.02
    
    return base_salary * (1 + raise_pct)

employees['new_salary'] = employees.apply(calculate_raise, axis=1)
employees['raise_amount'] = employees['new_salary'] - employees['salary']
print(employees[['name', 'salary', 'new_salary', 'raise_amount']])
print("\n")

# שמירה ל-CSV
employees[['name', 'salary', 'new_salary', 'raise_amount']].to_csv('csv/applay/7_1_apply_calculate_raise.csv', index=False)
print("csv/applay/7_1_apply_calculate_raise.csv נשמר")
print("\n")

# ============================================================================
# חלק 8: apply עם טיפול בשגיאות
# ============================================================================
print("\n" + "=" * 80)
print("חלק 8: apply עם טיפול בשגיאות")
print("=" * 80)

# יצירת Series עם ערכים שעלולים לגרום לשגיאות
mixed_data = pd.Series([10, 20, 'abc', 30, None, 40, 'xyz', 50])

print("\n8.1 Series עם ערכים מעורבים:")
print(mixed_data)
print("\n")

# שמירה ל-CSV
mixed_data.to_csv('csv/applay/8_1_mixed_data_initial.csv', index=True)
print("csv/applay/8_1_mixed_data_initial.csv נשמר")
print("\n")

print("8.2 apply עם טיפול בשגיאות - חישוב ריבוע:")
def safe_square(x):
    try:
        return float(x) ** 2
    except (ValueError, TypeError):
        return None

result = mixed_data.apply(safe_square)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/8_2_apply_safe_square.csv', index=True)
print("csv/applay/8_2_apply_safe_square.csv נשמר")
print("\n")

print("8.3 apply עם טיפול בשגיאות - בדיקה אם מספר:")
def is_number(x):
    try:
        float(x)
        return True
    except (ValueError, TypeError):
        return False

result = mixed_data.apply(is_number)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/applay/8_3_apply_is_number.csv', index=True)
print("csv/applay/8_3_apply_is_number.csv נשמר")
print("\n")

# ============================================================================
# חלק 9: apply עם Series של Series (מבנים מקוננים)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 9: apply עם מבנים מקוננים")
print("=" * 80)

# יצירת DataFrame עם עמודה שמכילה רשימות
df_nested = pd.DataFrame({
    'name': ['Dan', 'Avi', 'Yael'],
    'scores': [[85, 90, 88], [92, 87, 91], [78, 85, 82]]
})

print("\n9.1 DataFrame עם רשימות:")
print(df_nested)
print("\n")

# שמירה ל-CSV
df_nested.to_csv('csv/applay/9_1_nested_dataframe_initial.csv', index=False)
print("csv/applay/9_1_nested_dataframe_initial.csv נשמר")
print("\n")

print("9.2 apply לחישוב ממוצע ציונים:")
df_nested['avg_score'] = df_nested['scores'].apply(np.mean)
print(df_nested)
print("\n")

# שמירה ל-CSV
df_nested.to_csv('csv/applay/9_2_apply_avg_score.csv', index=False)
print("csv/applay/9_2_apply_avg_score.csv נשמר")
print("\n")

print("9.3 apply לחישוב ציון מקסימלי:")
df_nested['max_score'] = df_nested['scores'].apply(np.max)
print(df_nested[['name', 'scores', 'max_score']])
print("\n")

# שמירה ל-CSV
df_nested[['name', 'scores', 'max_score']].to_csv('csv/applay/9_3_apply_max_score.csv', index=False)
print("csv/applay/9_3_apply_max_score.csv נשמר")
print("\n")

# ============================================================================
# סיכום
# ============================================================================
print("\n" + "=" * 80)
print("סיכום - מתי להשתמש ב-apply")
print("=" * 80)
print("""
┌─────────────────────────────────────────────────────────────────────────┐
│ מתי להשתמש ב-apply:                                                     │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│ ✅ על Series:                                                            │
│    - כשצריך להפעיל פונקציה מותאמת אישית על כל ערך                      │
│    - כשצריך תנאים מורכבים                                               │
│    - כשצריך גישה לפרמטרים נוספים                                        │
│                                                                          │
│ ✅ על DataFrame (axis=0 - עמודות):                                      │
│    - חישוב סטטיסטיקות על כל עמודה                                       │
│    - בדיקת תכונות של כל עמודה                                           │
│                                                                          │
│ ✅ על DataFrame (axis=1 - שורות):                                       │
│    - חישובים שמשלבים מספר עמודות                                        │
│    - יצירת ערכים חדשים על בסיס מספר עמודות                             │
│    - קטגוריזציה מורכבת                                                  │
│                                                                          │
│ ⚠️ שים לב:                                                               │
│    - apply יכול להיות איטי על DataFrames גדולים                        │
│    - אם אפשר, עדיף להשתמש בפונקציות וקטוריות (vectorized)              │
│    - map מהיר יותר מ-apply על Series                                    │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ דוגמאות apply הושלמו! 🎉")
print("=" * 80)

