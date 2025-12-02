"""
============================================================================
דוגמאות מקיפות לשימוש ב-merge ו-concat ב-pandas
============================================================================
קובץ זה מדגים את כל הדרכים לשלב DataFrames:
- merge - שילוב חכם לפי מפתחות (Keys) וסוגי join
- concat - חיבור פשוט של טבלאות, לפי שורות או עמודות
============================================================================
"""

import pandas as pd
import numpy as np
import os

# יצירת תיקיית csv/marge אם היא לא קיימת
os.makedirs('csv/marge', exist_ok=True)

# ============================================================================
# חלק 1: Merge - מבוא
# ============================================================================
print("=" * 80)
print("חלק 1: Merge - מבוא")
print("=" * 80)

print("""
📝 מה עושה Merge:
- מאפשר לשלב שני DataFrames או יותר לפי עמודות או אינדקסים
- נותן אפשרות לבצע סוגי joins שונים: inner, outer, left, right, cross
- שימושי כשצריך לשלב נתונים מטבלאות שונות לפי מפתח משותף
""")

# יצירת DataFrames לדוגמה
df1 = pd.DataFrame({
    'id': [1, 2, 3, 4],
    'name': ['Dan', 'Avi', 'Yael', 'Moshe'],
    'age': [25, 30, 22, 35]
})

df2 = pd.DataFrame({
    'id': [2, 3, 4, 5],
    'city': ['Tel Aviv', 'Jerusalem', 'Haifa', 'Beer Sheva'],
    'salary': [5000, 7000, 4500, 6000]
})

print("\n1.1 DataFrame שמאלי (df1):")
print(df1)
print("\n")

# שמירה ל-CSV
df1.to_csv('csv/marge/1_1_dataframe_left.csv', index=False)
print("csv/marge/1_1_dataframe_left.csv נשמר")
print("\n")

print("1.2 DataFrame ימני (df2):")
print(df2)
print("\n")

# שמירה ל-CSV
df2.to_csv('csv/marge/1_2_dataframe_right.csv', index=False)
print("csv/marge/1_2_dataframe_right.csv נשמר")
print("\n")

# ============================================================================
# חלק 2: Merge - Inner Join
# ============================================================================
print("\n" + "=" * 80)
print("חלק 2: Merge - Inner Join")
print("=" * 80)

print("""
📝 Inner Join:
- מחזיר רק את השורות שיש להן ערך משותף בשני ה-DataFrames
- כל השורות שלא קיימות בשני הטבלאות נמחקות
""")

print("2.1 Inner Join - לפי עמודה 'id':")
result = pd.merge(df1, df2, on='id', how='inner')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/2_1_inner_join.csv', index=False)
print("csv/marge/2_1_inner_join.csv נשמר")
print("\n")

print("2.2 Inner Join - עם how='inner' (ברירת מחדל):")
result = pd.merge(df1, df2, on='id')  # how='inner' הוא ברירת מחדל
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/2_2_inner_join_default.csv', index=False)
print("csv/marge/2_2_inner_join_default.csv נשמר")
print("\n")

# ============================================================================
# חלק 3: Merge - Left Join
# ============================================================================
print("\n" + "=" * 80)
print("חלק 3: Merge - Left Join")
print("=" * 80)

print("""
📝 Left Join:
- מחזיר את כל השורות מהטבלה השמאלית (df1)
- מוסיף נתונים מהטבלה הימנית (df2) אם יש התאמה
- אם אין התאמה, הערכים מהטבלה הימנית יהיו NaN
""")

print("3.1 Left Join - כל השורות מ-df1:")
result = pd.merge(df1, df2, on='id', how='left')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/3_1_left_join.csv', index=False)
print("csv/marge/3_1_left_join.csv נשמר")
print("\n")

# ============================================================================
# חלק 4: Merge - Right Join
# ============================================================================
print("\n" + "=" * 80)
print("חלק 4: Merge - Right Join")
print("=" * 80)

print("""
📝 Right Join:
- מחזיר את כל השורות מהטבלה הימנית (df2)
- מוסיף נתונים מהטבלה השמאלית (df1) אם יש התאמה
- אם אין התאמה, הערכים מהטבלה השמאלית יהיו NaN
""")

print("4.1 Right Join - כל השורות מ-df2:")
result = pd.merge(df1, df2, on='id', how='right')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/4_1_right_join.csv', index=False)
print("csv/marge/4_1_right_join.csv נשמר")
print("\n")

# ============================================================================
# חלק 5: Merge - Outer Join (Full Outer Join)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 5: Merge - Outer Join (Full Outer Join)")
print("=" * 80)

print("""
📝 Outer Join:
- מחזיר את כל השורות משני ה-DataFrames
- אם יש התאמה - מצרף את הנתונים
- אם אין התאמה - הערכים מהטבלה השנייה יהיו NaN
""")

print("5.1 Outer Join - כל השורות משני ה-DataFrames:")
result = pd.merge(df1, df2, on='id', how='outer')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/5_1_outer_join.csv', index=False)
print("csv/marge/5_1_outer_join.csv נשמר")
print("\n")

# ============================================================================
# חלק 6: Merge - Cross Join
# ============================================================================
print("\n" + "=" * 80)
print("חלק 6: Merge - Cross Join")
print("=" * 80)

print("""
📝 Cross Join:
- מכפיל את כל השורות של שני ה-DataFrames (Cartesian product)
- כל שורה מהטבלה הראשונה משולבת עם כל שורה מהטבלה השנייה
- ⚠️ יכול ליצור DataFrames גדולים מאוד!
""")

# יצירת DataFrames קטנים יותר לדוגמה
df_small1 = pd.DataFrame({'color': ['red', 'blue']})
df_small2 = pd.DataFrame({'size': ['S', 'M', 'L']})

print("\n6.1 DataFrame 1:")
print(df_small1)
print("\n")

# שמירה ל-CSV
df_small1.to_csv('csv/marge/6_1_dataframe_small1.csv', index=False)
print("csv/marge/6_1_dataframe_small1.csv נשמר")
print("\n")

print("6.2 DataFrame 2:")
print(df_small2)
print("\n")

# שמירה ל-CSV
df_small2.to_csv('csv/marge/6_2_dataframe_small2.csv', index=False)
print("csv/marge/6_2_dataframe_small2.csv נשמר")
print("\n")

print("6.3 Cross Join - מכפלת כל השורות:")
result = pd.merge(df_small1, df_small2, how='cross')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/6_3_cross_join.csv', index=False)
print("csv/marge/6_3_cross_join.csv נשמר")
print("\n")

# ============================================================================
# חלק 7: Merge - עם עמודות שונות בשם
# ============================================================================
print("\n" + "=" * 80)
print("חלק 7: Merge - עם עמודות שונות בשם")
print("=" * 80)

# יצירת DataFrames עם שמות עמודות שונים
df3 = pd.DataFrame({
    'employee_id': [1, 2, 3, 4],
    'name': ['Dan', 'Avi', 'Yael', 'Moshe']
})

df4 = pd.DataFrame({
    'worker_id': [2, 3, 4, 5],
    'department': ['IT', 'HR', 'Marketing', 'Sales']
})

print("\n7.1 DataFrame עם 'employee_id':")
print(df3)
print("\n")

# שמירה ל-CSV
df3.to_csv('csv/marge/7_1_dataframe_employee_id.csv', index=False)
print("csv/marge/7_1_dataframe_employee_id.csv נשמר")
print("\n")

print("7.2 DataFrame עם 'worker_id':")
print(df4)
print("\n")

# שמירה ל-CSV
df4.to_csv('csv/marge/7_2_dataframe_worker_id.csv', index=False)
print("csv/marge/7_2_dataframe_worker_id.csv נשמר")
print("\n")

print("7.3 Merge עם left_on ו-right_on:")
result = pd.merge(df3, df4, left_on='employee_id', right_on='worker_id', how='inner')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/7_3_merge_left_on_right_on.csv', index=False)
print("csv/marge/7_3_merge_left_on_right_on.csv נשמר")
print("\n")

print("7.4 Merge עם left_on ו-right_on - הסרת עמודה כפולה:")
result = pd.merge(df3, df4, left_on='employee_id', right_on='worker_id', how='inner')
result = result.drop(columns=['worker_id'])  # הסרת העמודה הכפולה
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/7_4_merge_drop_duplicate_column.csv', index=False)
print("csv/marge/7_4_merge_drop_duplicate_column.csv נשמר")
print("\n")

# ============================================================================
# חלק 8: Merge - לפי מספר עמודות
# ============================================================================
print("\n" + "=" * 80)
print("חלק 8: Merge - לפי מספר עמודות")
print("=" * 80)

# יצירת DataFrames עם מספר מפתחות
df5 = pd.DataFrame({
    'first_name': ['Dan', 'Avi', 'Yael'],
    'last_name': ['Cohen', 'Levi', 'Mizrahi'],
    'age': [25, 30, 22]
})

df6 = pd.DataFrame({
    'first_name': ['Dan', 'Avi', 'Yael'],
    'last_name': ['Cohen', 'Levi', 'Mizrahi'],
    'city': ['Tel Aviv', 'Jerusalem', 'Haifa']
})

print("\n8.1 DataFrame 1:")
print(df5)
print("\n")

# שמירה ל-CSV
df5.to_csv('csv/marge/8_1_dataframe_multiple_keys1.csv', index=False)
print("csv/marge/8_1_dataframe_multiple_keys1.csv נשמר")
print("\n")

print("8.2 DataFrame 2:")
print(df6)
print("\n")

# שמירה ל-CSV
df6.to_csv('csv/marge/8_2_dataframe_multiple_keys2.csv', index=False)
print("csv/marge/8_2_dataframe_multiple_keys2.csv נשמר")
print("\n")

print("8.3 Merge לפי מספר עמודות:")
result = pd.merge(df5, df6, on=['first_name', 'last_name'], how='inner')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/8_3_merge_by_multiple_columns.csv', index=False)
print("csv/marge/8_3_merge_by_multiple_columns.csv נשמר")
print("\n")

# ============================================================================
# חלק 9: Merge - לפי אינדקס
# ============================================================================
print("\n" + "=" * 80)
print("חלק 9: Merge - לפי אינדקס")
print("=" * 80)

# יצירת DataFrames עם אינדקס מותאם
df7 = pd.DataFrame({
    'name': ['Dan', 'Avi', 'Yael'],
    'age': [25, 30, 22]
}, index=['a', 'b', 'c'])

df8 = pd.DataFrame({
    'city': ['Tel Aviv', 'Jerusalem', 'Haifa'],
    'salary': [5000, 7000, 4500]
}, index=['b', 'c', 'd'])

print("\n9.1 DataFrame 1 (עם אינדקס):")
print(df7)
print("\n")

# שמירה ל-CSV
df7.to_csv('csv/marge/9_1_dataframe_with_index1.csv', index=True)
print("csv/marge/9_1_dataframe_with_index1.csv נשמר")
print("\n")

print("9.2 DataFrame 2 (עם אינדקס):")
print(df8)
print("\n")

# שמירה ל-CSV
df8.to_csv('csv/marge/9_2_dataframe_with_index2.csv', index=True)
print("csv/marge/9_2_dataframe_with_index2.csv נשמר")
print("\n")

print("9.3 Merge לפי אינדקס - left_index=True, right_index=True:")
result = pd.merge(df7, df8, left_index=True, right_index=True, how='inner')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/9_3_merge_by_index_inner.csv', index=True)
print("csv/marge/9_3_merge_by_index_inner.csv נשמר")
print("\n")

print("9.4 Merge לפי אינדקס - left join:")
result = pd.merge(df7, df8, left_index=True, right_index=True, how='left')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/9_4_merge_by_index_left.csv', index=True)
print("csv/marge/9_4_merge_by_index_left.csv נשמר")
print("\n")

# ============================================================================
# חלק 10: Merge - suffixes (סיומות)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 10: Merge - suffixes (סיומות)")
print("=" * 80)

# יצירת DataFrames עם עמודות בעלות אותו שם
df9 = pd.DataFrame({
    'id': [1, 2, 3],
    'value': [10, 20, 30]
})

df10 = pd.DataFrame({
    'id': [2, 3, 4],
    'value': [15, 25, 35]  # עמודה עם אותו שם!
})

print("\n10.1 DataFrame 1:")
print(df9)
print("\n")

# שמירה ל-CSV
df9.to_csv('csv/marge/10_1_dataframe_suffixes1.csv', index=False)
print("csv/marge/10_1_dataframe_suffixes1.csv נשמר")
print("\n")

print("10.2 DataFrame 2 (עם עמודה 'value' גם כן):")
print(df10)
print("\n")

# שמירה ל-CSV
df10.to_csv('csv/marge/10_2_dataframe_suffixes2.csv', index=False)
print("csv/marge/10_2_dataframe_suffixes2.csv נשמר")
print("\n")

print("10.3 Merge עם suffixes - כדי להבדיל בין העמודות:")
result = pd.merge(df9, df10, on='id', how='inner', suffixes=('_left', '_right'))
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/10_3_merge_with_suffixes.csv', index=False)
print("csv/marge/10_3_merge_with_suffixes.csv נשמר")
print("\n")

# ============================================================================
# חלק 11: Concat - מבוא
# ============================================================================
print("\n" + "=" * 80)
print("חלק 11: Concat - מבוא")
print("=" * 80)

print("""
📝 מה עושה Concat:
- מחבר כמה DataFrames או Series יחד ל-DataFrame אחד
- עובד כמו "להדביק קוביות": מעל זה לזה (row-wise) או זו לצד זו (column-wise)
- שימושי כשצריך לשלב טבלאות עם נתונים דומים או להרחיב את ה-DataFrame
""")

# יצירת DataFrames לדוגמה
df_a = pd.DataFrame({
    'name': ['Dan', 'Avi'],
    'age': [25, 30],
    'city': ['Tel Aviv', 'Jerusalem']
})

df_b = pd.DataFrame({
    'name': ['Yael', 'Moshe'],
    'age': [22, 35],
    'city': ['Haifa', 'Tel Aviv']
})

print("\n11.1 DataFrame A:")
print(df_a)
print("\n")

# שמירה ל-CSV
df_a.to_csv('csv/marge/11_1_dataframe_a.csv', index=False)
print("csv/marge/11_1_dataframe_a.csv נשמר")
print("\n")

print("11.2 DataFrame B:")
print(df_b)
print("\n")

# שמירה ל-CSV
df_b.to_csv('csv/marge/11_2_dataframe_b.csv', index=False)
print("csv/marge/11_2_dataframe_b.csv נשמר")
print("\n")

# ============================================================================
# חלק 12: Concat - Row-wise (axis=0)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 12: Concat - Row-wise (axis=0) - שורות")
print("=" * 80)

print("""
📝 Concat עם axis=0:
- מחבר את ה-DataFrames אחד מעל השני (שורות)
- כל DataFrame מוסיף שורות חדשות
- העמודות צריכות להיות זהות (או דומות)
""")

print("12.1 Concat - שורות (axis=0, ברירת מחדל):")
result = pd.concat([df_a, df_b], axis=0)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/12_1_concat_row_wise.csv', index=False)
print("csv/marge/12_1_concat_row_wise.csv נשמר")
print("\n")

print("12.2 Concat - עם ignore_index=True (אינדקס חדש רציף):")
result = pd.concat([df_a, df_b], axis=0, ignore_index=True)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/12_2_concat_row_wise_ignore_index.csv', index=False)
print("csv/marge/12_2_concat_row_wise_ignore_index.csv נשמר")
print("\n")

# ============================================================================
# חלק 13: Concat - Column-wise (axis=1)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 13: Concat - Column-wise (axis=1) - עמודות")
print("=" * 80)

print("""
📝 Concat עם axis=1:
- מחבר את ה-DataFrames זה לצד זה (עמודות)
- כל DataFrame מוסיף עמודות חדשות
- האינדקסים צריכים להיות זהים (או דומים)
""")

# יצירת DataFrames עם אותו אינדקס
df_c = pd.DataFrame({
    'age': [25, 30, 22],
    'salary': [5000, 7000, 4500]
}, index=[0, 1, 2])

df_d = pd.DataFrame({
    'city': ['Tel Aviv', 'Jerusalem', 'Haifa'],
    'department': ['IT', 'HR', 'IT']
}, index=[0, 1, 2])

print("\n13.1 DataFrame C:")
print(df_c)
print("\n")

# שמירה ל-CSV
df_c.to_csv('csv/marge/13_1_dataframe_c.csv', index=True)
print("csv/marge/13_1_dataframe_c.csv נשמר")
print("\n")

print("13.2 DataFrame D:")
print(df_d)
print("\n")

# שמירה ל-CSV
df_d.to_csv('csv/marge/13_2_dataframe_d.csv', index=True)
print("csv/marge/13_2_dataframe_d.csv נשמר")
print("\n")

print("13.3 Concat - עמודות (axis=1):")
result = pd.concat([df_c, df_d], axis=1)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/13_3_concat_column_wise.csv', index=True)
print("csv/marge/13_3_concat_column_wise.csv נשמר")
print("\n")

# ============================================================================
# חלק 14: Concat - עם אינדקסים שונים
# ============================================================================
print("\n" + "=" * 80)
print("חלק 14: Concat - עם אינדקסים שונים")
print("=" * 80)

# יצירת DataFrames עם אינדקסים שונים
df_e = pd.DataFrame({
    'value1': [10, 20, 30]
}, index=['a', 'b', 'c'])

df_f = pd.DataFrame({
    'value2': [40, 50]
}, index=['c', 'd'])

print("\n14.1 DataFrame E (אינדקס: a, b, c):")
print(df_e)
print("\n")

# שמירה ל-CSV
df_e.to_csv('csv/marge/14_1_dataframe_e.csv', index=True)
print("csv/marge/14_1_dataframe_e.csv נשמר")
print("\n")

print("14.2 DataFrame F (אינדקס: c, d):")
print(df_f)
print("\n")

# שמירה ל-CSV
df_f.to_csv('csv/marge/14_2_dataframe_f.csv', index=True)
print("csv/marge/14_2_dataframe_f.csv נשמר")
print("\n")

print("14.3 Concat - שורות עם אינדקסים שונים:")
result = pd.concat([df_e, df_f], axis=0)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/14_3_concat_rows_different_index.csv', index=True)
print("csv/marge/14_3_concat_rows_different_index.csv נשמר")
print("\n")

print("14.4 Concat - עמודות עם אינדקסים שונים:")
result = pd.concat([df_e, df_f], axis=1)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/14_4_concat_columns_different_index.csv', index=True)
print("csv/marge/14_4_concat_columns_different_index.csv נשמר")
print("\n")

# ============================================================================
# חלק 15: Concat - עם keys (מפתחות)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 15: Concat - עם keys (מפתחות)")
print("=" * 80)

print("""
📝 Concat עם keys:
- מאפשר לזהות מאיזה DataFrame הגיעה כל שורה
- יוצר MultiIndex
""")

print("15.1 Concat עם keys - לזיהוי מקור הנתונים:")
result = pd.concat([df_a, df_b], axis=0, keys=['group1', 'group2'])
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/15_1_concat_with_keys.csv', index=True)
print("csv/marge/15_1_concat_with_keys.csv נשמר")
print("\n")

print("15.2 גישה לנתונים לפי key:")
group1_data = result.loc['group1']
print(group1_data)
print("\n")

# שמירה ל-CSV
group1_data.to_csv('csv/marge/15_2_concat_group1_data.csv', index=True)
print("csv/marge/15_2_concat_group1_data.csv נשמר")
print("\n")

# ============================================================================
# חלק 16: Concat - מספר DataFrames
# ============================================================================
print("\n" + "=" * 80)
print("חלק 16: Concat - מספר DataFrames")
print("=" * 80)

df_g = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df_h = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})
df_i = pd.DataFrame({'A': [9, 10], 'B': [11, 12]})

# שמירה ל-CSV
df_g.to_csv('csv/marge/16_0_dataframe_g.csv', index=False)
df_h.to_csv('csv/marge/16_0_dataframe_h.csv', index=False)
df_i.to_csv('csv/marge/16_0_dataframe_i.csv', index=False)
print("csv/marge/16_0_dataframe_g.csv, 16_0_dataframe_h.csv, 16_0_dataframe_i.csv נשמרו")
print("\n")

print("\n16.1 Concat של 3 DataFrames:")
result = pd.concat([df_g, df_h, df_i], axis=0, ignore_index=True)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/16_1_concat_3_dataframes.csv', index=False)
print("csv/marge/16_1_concat_3_dataframes.csv נשמר")
print("\n")

# ============================================================================
# חלק 17: Concat - עם Series
# ============================================================================
print("\n" + "=" * 80)
print("חלק 17: Concat - עם Series")
print("=" * 80)

series1 = pd.Series([1, 2, 3], name='numbers')
series2 = pd.Series([4, 5, 6], name='numbers')

print("\n17.1 Series 1:")
print(series1)
print("\n")

# שמירה ל-CSV
series1.to_csv('csv/marge/17_1_series1.csv', index=True)
print("csv/marge/17_1_series1.csv נשמר")
print("\n")

print("17.2 Series 2:")
print(series2)
print("\n")

# שמירה ל-CSV
series2.to_csv('csv/marge/17_2_series2.csv', index=True)
print("csv/marge/17_2_series2.csv נשמר")
print("\n")

print("17.3 Concat של Series - יוצר DataFrame:")
result = pd.concat([series1, series2], axis=0, ignore_index=True)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/17_3_concat_series_axis0.csv', index=True)
print("csv/marge/17_3_concat_series_axis0.csv נשמר")
print("\n")

print("17.4 Concat של Series - עם axis=1 (עמודות):")
result = pd.concat([series1, series2], axis=1)
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/17_4_concat_series_axis1.csv', index=True)
print("csv/marge/17_4_concat_series_axis1.csv נשמר")
print("\n")

# ============================================================================
# חלק 18: דוגמאות מעשיות - Merge
# ============================================================================
print("\n" + "=" * 80)
print("חלק 18: דוגמאות מעשיות - Merge")
print("=" * 80)

# יצירת DataFrames ריאליסטיים
employees = pd.DataFrame({
    'employee_id': [101, 102, 103, 104, 105],
    'name': ['Dan', 'Avi', 'Yael', 'Moshe', 'Noam'],
    'department_id': [1, 2, 1, 3, 2]
})

departments = pd.DataFrame({
    'department_id': [1, 2, 3, 4],
    'department_name': ['IT', 'HR', 'Marketing', 'Sales'],
    'manager': ['David', 'Sarah', 'Michael', 'Rachel']
})

print("\n18.1 טבלת עובדים:")
print(employees)
print("\n")

# שמירה ל-CSV
employees.to_csv('csv/marge/18_1_employees.csv', index=False)
print("csv/marge/18_1_employees.csv נשמר")
print("\n")

print("18.2 טבלת מחלקות:")
print(departments)
print("\n")

# שמירה ל-CSV
departments.to_csv('csv/marge/18_2_departments.csv', index=False)
print("csv/marge/18_2_departments.csv נשמר")
print("\n")

print("18.3 Merge - הוספת פרטי מחלקה לכל עובד (left join):")
result = pd.merge(employees, departments, on='department_id', how='left')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/18_3_merge_employees_departments_left.csv', index=False)
print("csv/marge/18_3_merge_employees_departments_left.csv נשמר")
print("\n")

print("18.4 Merge - רק עובדים שיש להם מחלקה (inner join):")
result = pd.merge(employees, departments, on='department_id', how='inner')
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/marge/18_4_merge_employees_departments_inner.csv', index=False)
print("csv/marge/18_4_merge_employees_departments_inner.csv נשמר")
print("\n")

# ============================================================================
# חלק 19: דוגמאות מעשיות - Concat
# ============================================================================
print("\n" + "=" * 80)
print("חלק 19: דוגמאות מעשיות - Concat")
print("=" * 80)

# יצירת נתונים חודשיים
january = pd.DataFrame({
    'product': ['A', 'B', 'C'],
    'sales': [100, 200, 150]
})

february = pd.DataFrame({
    'product': ['A', 'B', 'C'],
    'sales': [120, 180, 160]
})

march = pd.DataFrame({
    'product': ['A', 'B', 'C'],
    'sales': [110, 190, 170]
})

print("\n19.1 מכירות ינואר:")
print(january)
print("\n")

# שמירה ל-CSV
january.to_csv('csv/marge/19_1_sales_january.csv', index=False)
print("csv/marge/19_1_sales_january.csv נשמר")
print("\n")

print("19.2 מכירות פברואר:")
print(february)
print("\n")

# שמירה ל-CSV
february.to_csv('csv/marge/19_2_sales_february.csv', index=False)
print("csv/marge/19_2_sales_february.csv נשמר")
print("\n")

print("19.3 מכירות מרץ:")
print(march)
print("\n")

# שמירה ל-CSV
march.to_csv('csv/marge/19_3_sales_march.csv', index=False)
print("csv/marge/19_3_sales_march.csv נשמר")
print("\n")

print("19.4 Concat - איחוד כל החודשים:")
all_months = pd.concat([january, february, march], axis=0, ignore_index=True)
print(all_months)
print("\n")

# שמירה ל-CSV
all_months.to_csv('csv/marge/19_4_concat_all_months.csv', index=False)
print("csv/marge/19_4_concat_all_months.csv נשמר")
print("\n")

print("19.5 Concat עם keys - לזיהוי חודש:")
all_months = pd.concat([january, february, march], axis=0, keys=['Jan', 'Feb', 'Mar'])
print(all_months)
print("\n")

# שמירה ל-CSV
all_months.to_csv('csv/marge/19_5_concat_all_months_with_keys.csv', index=True)
print("csv/marge/19_5_concat_all_months_with_keys.csv נשמר")
print("\n")

# ============================================================================
# חלק 20: השוואה בין Merge ו-Concat
# ============================================================================
print("\n" + "=" * 80)
print("חלק 20: השוואה בין Merge ו-Concat")
print("=" * 80)

print("""
┌─────────────────────────────────────────────────────────────────────────┐
│ מתי להשתמש ב-Merge ומתי ב-Concat:                                       │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│ 🔗 MERGE:                                                                │
│    ✅ כשצריך לשלב לפי מפתח משותף (Key)                                 │
│    ✅ כשצריך סוגי joins שונים (inner, outer, left, right)              │
│    ✅ כשהטבלאות שונות במבנה אבל יש מפתח משותף                          │
│    ✅ כשצריך שליטה על איך הנתונים מתאחדים                              │
│                                                                          │
│ 📊 CONCAT:                                                               │
│    ✅ כשצריך לחבר טבלאות זהות במבנה (שורות או עמודות)                 │
│    ✅ כשצריך להוסיף שורות חדשות (axis=0)                               │
│    ✅ כשצריך להוסיף עמודות חדשות (axis=1)                              │
│    ✅ כשהטבלאות דומות במבנה ואין צורך ב-join מורכב                     │
│                                                                          │
│ 📝 כלל אצבע:                                                             │
│    - Merge = "שילוב חכם" לפי מפתחות                                     │
│    - Concat = "הדבקה פשוטה" של טבלאות                                   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
""")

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
│ MERGE:                                                                   │
│  • how='inner' - רק התאמות (ברירת מחדל)                                │
│  • how='left' - כל השורות מהטבלה השמאלית                                │
│  • how='right' - כל השורות מהטבלה הימנית                               │
│  • how='outer' - כל השורות משני הטבלאות                                 │
│  • how='cross' - מכפלת כל השורות (Cartesian product)                   │
│  • on - עמודה משותפת                                                    │
│  • left_on, right_on - עמודות שונות בשם                                │
│  • suffixes - סיומות לעמודות עם אותו שם                                │
│                                                                          │
│ CONCAT:                                                                  │
│  • axis=0 - שורות (ברירת מחדל)                                         │
│  • axis=1 - עמודות                                                      │
│  • ignore_index=True - אינדקס חדש רציף                                 │
│  • keys - מפתחות לזיהוי מקור הנתונים                                    │
│                                                                          │
│ ⚠️ טיפים:                                                                │
│  • תמיד בדוק את התוצאה אחרי merge/concat                               │
│  • שים לב ל-duplicate keys ב-merge                                     │
│  • שים לב לאינדקסים ב-concat                                           │
│  • השתמש ב-suffixes כשצריך להבדיל בין עמודות זהות                     │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ דוגמאות Merge ו-Concat הושלמו! 🎉")
print("=" * 80)

