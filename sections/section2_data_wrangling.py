"""
============================================================================
סיכום מקיף - Section 2: Data Wrangling
============================================================================
קובץ זה מסכם את כל הנושאים של Section 2:
- Data cleaning (ניקוי נתונים)
- Working with the index (עבודה עם אינדקס)
- Reshaping data (שינוי צורת הנתונים)
- Aggregations and grouping (צירופים וקיבוץ)
- Time series (סדרות זמן)
============================================================================
"""

import pandas as pd
import numpy as np
import os

# יצירת תיקיית csv/section2 אם היא לא קיימת
os.makedirs('csv/section2', exist_ok=True)

# ============================================================================
# חלק 1: Data Cleaning - ניקוי נתונים
# ============================================================================
print("=" * 80)
print("חלק 1: Data Cleaning - ניקוי נתונים")
print("=" * 80)

# יצירת DataFrame לדוגמה - נתוני מוניות
taxis_data = {
    'vendorid': [2, 1, 2, 2, 2],
    'tpep_pickup_datetime': ['2019-10-23T16:39:42.000', '2019-10-23T16:32:08.000', 
                              '2019-10-23T16:08:44.000', '2019-10-23T16:22:44.000', 
                              '2019-10-23T16:45:11.000'],
    'tpep_dropoff_datetime': ['2019-10-23T17:14:10.000', '2019-10-23T16:45:26.000',
                               '2019-10-23T16:21:11.000', '2019-10-23T16:43:26.000',
                               '2019-10-23T16:58:49.000'],
    'passenger_count': [1, 1, 1, 1, 1],
    'trip_distance': [7.93, 2.00, 1.36, 1.00, 1.96],
    'ratecodeid': [1, 1, 1, 1, 1],
    'store_and_fwd_flag': ['N', 'N', 'N', 'N', 'N'],
    'pulocationid': [138, 11, 163, 170, 163],
    'dolocationid': [170, 26, 162, 163, 236],
    'payment_type': [1, 1, 1, 1, 1],
    'fare_amount': [29.5, 10.5, 9.5, 13.0, 10.5],
    'extra': [1.0, 1.0, 1.0, 1.0, 1.0],
    'mta_tax': [0.5, 0.5, 0.5, 0.5, 0.5],
    'tip_amount': [7.98, 0.00, 2.00, 4.32, 0.50],
    'tolls_amount': [6.12, 0.00, 0.00, 0.00, 0.00],
    'improvement_surcharge': [0.3, 0.3, 0.3, 0.3, 0.3],
    'total_amount': [47.90, 12.30, 15.80, 21.62, 15.30],
    'congestion_surcharge': [2.5, 0.0, 2.5, 2.5, 2.5]
}

taxis = pd.DataFrame(taxis_data)

print("\n1.1 DataFrame התחלתי:")
print("📝 הסבר: DataFrame זה מכיל נתוני נסיעות מוניות עם פרטים על:")
print("  - זמני איסוף והחזרה (pickup/dropoff)")
print("  - מרחק נסיעה, מספר נוסעים")
print("  - תשלומים (fare, tip, tolls, total)")
print("  - מיקומים (pickup/dropoff location)")
print(taxis.head())
print(f"\nעמודות: {taxis.columns.tolist()}")
print("\n")

# שמירה ל-CSV
taxis.head().to_csv('csv/section2/1_1_taxis_initial.csv', index=False)
print("csv/section2/1_1_taxis_initial.csv נשמר")
print("\n")

# ============================================================================
# 1.1 Dropping columns - מחיקת עמודות
# ============================================================================
print("\n1.2 Dropping columns - מחיקת עמודות")
print("=" * 80)

print("""
📝 מחיקת עמודות:
- משתמשים ב-drop() כדי למחוק עמודות
- אפשר למחוק לפי שם או לפי תנאי (regex)
""")

# מציאת עמודות למחיקה עם regex
mask = taxis.columns.str.contains('id$|store_and_fwd_flag', regex=True)
columns_to_drop = taxis.columns[mask]

print(f"עמודות למחיקה: {columns_to_drop.tolist()}")
print("\n")

# מחיקת העמודות
taxis = taxis.drop(columns=columns_to_drop)

print("1.3 DataFrame אחרי מחיקת עמודות:")
print("📝 הסבר: מחיקת עמודות עם drop() מאפשרת:")
print("  - להסיר עמודות לא רלוונטיות")
print("  - להשתמש ב-regex למציאת עמודות לפי תבנית")
print("  - לשפר ביצועים על ידי הקטנת גודל ה-DataFrame")
print(taxis.head())
print(f"\nעמודות: {taxis.columns.tolist()}")
print("\n")

# שמירה ל-CSV
taxis.head().to_csv('csv/section2/1_3_taxis_after_drop.csv', index=False)
print("csv/section2/1_3_taxis_after_drop.csv נשמר")
print("\n")

print("💡 טיפ: דרך נוספת - בחירת העמודות שרוצים לשמור:")
print("# taxis = taxis.loc[:, ~mask]  # שומר רק את העמודות שלא תואמות ל-mask")
print("\n")

# ============================================================================
# דוגמאות נוספות לשימוש ב-.str.contains() עם regex
# ============================================================================
print("\n📚 דוגמאות נוספות לשימוש ב-.str.contains() עם regex")
print("=" * 80)

# יצירת DataFrame לדוגמה עם שמות עמודות מגוונים
example_df = pd.DataFrame({
    'user_id': [1, 2, 3],
    'customer_id': [101, 102, 103],
    'product_name': ['A', 'B', 'C'],
    'product_price': [10, 20, 30],
    'total_amount': [100, 200, 300],
    'date_created': ['2023-01-01', '2023-01-02', '2023-01-03'],
    'date_updated': ['2023-02-01', '2023-02-02', '2023-02-03'],
    'store_and_fwd_flag': ['Y', 'N', 'Y'],
    'vendor_id': [1, 2, 1],
    'payment_type': [1, 2, 1]
})

print("\nעמודות ב-DataFrame לדוגמה:")
print(example_df.columns.tolist())
print("\n")

# דוגמה 1: מציאת כל העמודות שמסתיימות ב-'id'
print("דוגמה 1: מציאת עמודות שמסתיימות ב-'id'")
print("📝 הסבר: 'id$' משמעותו - id בסוף השם")
print("  - $ = סוף המחרוזת ב-regex")
print("  - regex=True מאפשר שימוש בתבניות regex")
mask1 = example_df.columns.str.contains('id$', regex=True)
print(f"תבנית: 'id$' (id בסוף השם)")
print(f"תוצאה: {example_df.columns[mask1].tolist()}")
print(f"Mask: {mask1.tolist()}")
print("\n")

# שמירה ל-CSV
pd.DataFrame({
    'column': example_df.columns.tolist(),
    'matches_pattern': mask1.tolist(),
    'matched_columns': [col if mask1[i] else '' for i, col in enumerate(example_df.columns)]
}).to_csv('csv/section2/regex_example_1_id_end.csv', index=False)
print("csv/section2/regex_example_1_id_end.csv נשמר")
print("\n")

# דוגמה 2: מציאת עמודות שמתחילות ב-'date'
print("דוגמה 2: מציאת עמודות שמתחילות ב-'date'")
print("📝 הסבר: '^date' משמעותו - date בתחילת השם")
print("  - ^ = תחילת המחרוזת ב-regex")
print("  - שימושי למציאת עמודות עם קידומת מסוימת")
mask2 = example_df.columns.str.contains('^date', regex=True)
print(f"תבנית: '^date' (date בתחילת השם)")
print(f"תוצאה: {example_df.columns[mask2].tolist()}")
print(f"Mask: {mask2.tolist()}")
print("\n")

# שמירה ל-CSV
pd.DataFrame({
    'column': example_df.columns.tolist(),
    'matches_pattern': mask2.tolist(),
    'matched_columns': [col if mask2[i] else '' for i, col in enumerate(example_df.columns)]
}).to_csv('csv/section2/regex_example_2_date_start.csv', index=False)
print("csv/section2/regex_example_2_date_start.csv נשמר")
print("\n")

# דוגמה 3: מציאת עמודות שמכילות 'product' או 'price'
print("דוגמה 3: מציאת עמודות שמכילות 'product' או 'price'")
mask3 = example_df.columns.str.contains('product|price', regex=True)
print(f"תבנית: 'product|price' (product או price)")
print(f"תוצאה: {example_df.columns[mask3].tolist()}")
print(f"Mask: {mask3.tolist()}")
print("\n")

# דוגמה 4: מציאת עמודות שמכילות 'id' בכל מקום (לא רק בסוף)
print("דוגמה 4: מציאת עמודות שמכילות 'id' בכל מקום")
mask4 = example_df.columns.str.contains('id', regex=True)
print(f"תבנית: 'id' (id בכל מקום בשם)")
print(f"תוצאה: {example_df.columns[mask4].tolist()}")
print(f"Mask: {mask4.tolist()}")
print("\n")

# דוגמה 5: מציאת עמודות שמתחילות ב-'date' ומסתיימות ב-'d'
print("דוגמה 5: מציאת עמודות שמתחילות ב-'date' ומסתיימות ב-'d'")
mask5 = example_df.columns.str.contains('^date.*d$', regex=True)
print(f"תבנית: '^date.*d$' (מתחיל ב-date, מסתיים ב-d)")
print(f"תוצאה: {example_df.columns[mask5].tolist()}")
print(f"Mask: {mask5.tolist()}")
print("\n")

# דוגמה 6: מציאת עמודות שמכילות מספרים
print("דוגמה 6: מציאת עמודות שמכילות ספרות (0-9)")
mask6 = example_df.columns.str.contains(r'\d', regex=True)
print(f"תבנית: r'\\d' (כל עמודה שמכילה ספרה)")
print(f"תוצאה: {example_df.columns[mask6].tolist()}")
print(f"Mask: {mask6.tolist()}")
print("\n")

# דוגמה 7: מציאת עמודות שמכילות underscore (_)
print("דוגמה 7: מציאת עמודות שמכילות underscore")
mask7 = example_df.columns.str.contains('_', regex=True)
print(f"תבנית: '_' (כל עמודה שמכילה underscore)")
print(f"תוצאה: {example_df.columns[mask7].tolist()}")
print(f"Mask: {mask7.tolist()}")
print("\n")

# דוגמה 8: שימוש ב-case insensitive (לא רגיש לאותיות גדולות/קטנות)
print("דוגמה 8: חיפוש לא רגיש לאותיות גדולות/קטנות")
example_df2 = pd.DataFrame({
    'UserID': [1, 2],
    'userid': [3, 4],
    'USER_ID': [5, 6],
    'name': ['A', 'B']
})
mask8 = example_df2.columns.str.contains('user.*id', regex=True, case=False)
print(f"תבנית: 'user.*id' עם case=False")
print(f"עמודות: {example_df2.columns.tolist()}")
print(f"תוצאה: {example_df2.columns[mask8].tolist()}")
print(f"Mask: {mask8.tolist()}")
print("\n")

# דוגמה 9: שימוש מעשי - מחיקת כל העמודות שמכילות 'date'
print("דוגמה 9: שימוש מעשי - מחיקת עמודות שמכילות 'date'")
print("📝 הסבר: זה דוגמה מעשית לשימוש ב-regex לניקוי נתונים")
print("  - מוצא כל העמודות שמכילות 'date' (בכל מקום בשם)")
print("  - מוחק אותן עם drop()")
print("  - שימושי לניקוי אוטומטי של עמודות לא רצויות")
example_df3 = example_df.copy()
mask9 = example_df3.columns.str.contains('date', regex=True)
columns_to_drop = example_df3.columns[mask9]
print(f"עמודות לפני מחיקה: {example_df3.columns.tolist()}")
print(f"עמודות למחיקה: {columns_to_drop.tolist()}")
example_df3 = example_df3.drop(columns=columns_to_drop)
print(f"עמודות אחרי מחיקה: {example_df3.columns.tolist()}")
print("\n")

# שמירה ל-CSV
pd.DataFrame({
    'stage': ['before', 'to_drop', 'after'],
    'columns': [str(example_df.columns.tolist()), str(columns_to_drop.tolist()), str(example_df3.columns.tolist())]
}).to_csv('csv/section2/regex_example_9_drop_date_columns.csv', index=False)
example_df3.to_csv('csv/section2/regex_example_9_result_after_drop.csv', index=False)
print("csv/section2/regex_example_9_drop_date_columns.csv נשמר")
print("csv/section2/regex_example_9_result_after_drop.csv נשמר")
print("\n")

# דוגמה 10: בחירת עמודות עם תנאי מורכב
print("דוגמה 10: בחירת עמודות עם תנאי מורכב")
print("📝 הסבר: תנאי מורכב עם | (OR) מאפשר למצוא עמודות שמתאימות למספר תבניות")
print("  - '^product|amount' = מתחיל ב-product או מכיל amount")
print("  - שימושי לבחירת קבוצת עמודות לפי מספר קריטריונים")
# כל העמודות שמתחילות ב-'product' או מכילות 'amount'
mask10 = example_df.columns.str.contains('^product|amount', regex=True)
selected_columns = example_df.columns[mask10]
print(f"תבנית: '^product|amount' (מתחיל ב-product או מכיל amount)")
print(f"עמודות נבחרות: {selected_columns.tolist()}")
print(f"DataFrame עם עמודות נבחרות:")
print(example_df[selected_columns])
print("\n")

# שמירה ל-CSV
example_df[selected_columns].to_csv('csv/section2/regex_example_10_selected_columns.csv', index=False)
print("csv/section2/regex_example_10_selected_columns.csv נשמר")
print("\n")

print("=" * 80)
print("💡 סיכום דפוסי regex נפוצים:")
print("  - 'id$' - מסתיים ב-id")
print("  - '^date' - מתחיל ב-date")
print("  - 'product|price' - מכיל product או price")
print("  - '^date.*d$' - מתחיל ב-date ומסתיים ב-d")
print("  - r'\\d' - מכיל ספרה")
print("  - case=False - לא רגיש לאותיות גדולות/קטנות")
print("=" * 80)
print("\n")

# ============================================================================
# 1.2 Renaming columns - שינוי שמות עמודות
# ============================================================================
print("\n1.4 Renaming columns - שינוי שמות עמודות")
print("=" * 80)

print("""
📝 שינוי שמות עמודות:
- משתמשים ב-rename() עם מילון של שמות ישנים -> חדשים
- אפשר גם להשתמש ב-lambda functions
""")

taxis = taxis.rename(
    columns={
        'tpep_pickup_datetime': 'pickup',
        'tpep_dropoff_datetime': 'dropoff'
    }
)

print("1.5 DataFrame אחרי שינוי שמות:")
print("📝 הסבר: שינוי שמות עמודות חשוב כדי:")
print("  - להפוך שמות לקריאים יותר")
print("  - להסיר רווחים ותווים מיוחדים")
print("  - ליצור שמות עקביים ב-DataFrame")
print(f"עמודות: {taxis.columns.tolist()}")
print("\n")

# שמירה ל-CSV - רשימת עמודות
pd.Series(taxis.columns.tolist(), name='columns').to_csv('csv/section2/1_5_columns_after_rename.csv', index=False)
print("csv/section2/1_5_columns_after_rename.csv נשמר")
print("\n")

# ============================================================================
# 1.3 Type conversion - המרת סוגי נתונים
# ============================================================================
print("\n1.6 Type conversion - המרת סוגי נתונים")
print("=" * 80)

print("1.7 סוגי הנתונים לפני המרה:")
print(taxis.dtypes)
print("\n")

print("""
📝 המרת סוגי נתונים:
- pickup ו-dropoff צריכים להיות datetime
- משתמשים ב-pd.to_datetime() להמרה
""")

# המרת עמודות תאריך
taxis[['pickup', 'dropoff']] = taxis[['pickup', 'dropoff']].apply(pd.to_datetime)

print("1.8 סוגי הנתונים אחרי המרה:")
print("📝 הסבר: המרת סוגי נתונים מאפשרת:")
print("  - לבצע חישובי זמן על תאריכים (datetime)")
print("  - לבצע חישובים מתמטיים על מספרים (numeric)")
print("  - לחסוך זיכרון על ידי שימוש בסוגים מתאימים")
print(taxis.dtypes)
print("\n")

# שמירה ל-CSV
taxis.dtypes.to_frame('dtype').to_csv('csv/section2/1_8_dtypes_after_conversion.csv', index=True)
print("csv/section2/1_8_dtypes_after_conversion.csv נשמר")
print("\n")

print("💡 טיפים נוספים להמרת סוגים:")
print("  - pd.to_numeric() - להמרה למספרים")
print("  - astype() - המרה כללית לסוג אחר")
print("\n")

# ============================================================================
# 1.4 Creating new columns - יצירת עמודות חדשות
# ============================================================================
print("\n1.9 Creating new columns - יצירת עמודות חדשות")
print("=" * 80)

print("""
📝 יצירת עמודות חדשות:
- משתמשים ב-assign() ליצירת מספר עמודות בבת אחת
- אפשר להשתמש ב-lambda functions
- דרך נוספת: df['new_col'] = <values>
""")

taxis = taxis.assign(
    elapsed_time=lambda x: x.dropoff - x.pickup,  # זמן הנסיעה
    cost_before_tip=lambda x: x.total_amount - x.tip_amount,  # עלות לפני טיפ
    tip_pct=lambda x: x.tip_amount / x.cost_before_tip,  # אחוז טיפ
    fees=lambda x: x.cost_before_tip - x.fare_amount,  # אגרות ומיסים
    avg_speed=lambda x: x.trip_distance.div(
        x.elapsed_time.dt.total_seconds() / 3600  # המרה לשעות
    )  # מהירות ממוצעת
)

print("1.10 DataFrame עם עמודות חדשות:")
print("📝 הסבר: יצירת עמודות חדשות מאפשרת:")
print("  - לחשב מדדים מותאמים אישית (elapsed_time, tip_pct, avg_speed)")
print("  - לשלב מספר עמודות קיימות")
print("  - להשתמש ב-lambda functions לחישובים מורכבים")
print(taxis[['pickup', 'dropoff', 'trip_distance', 'elapsed_time', 
             'cost_before_tip', 'tip_pct', 'fees', 'avg_speed']].head(2))
print("\n")

# שמירה ל-CSV
taxis[['pickup', 'dropoff', 'trip_distance', 'elapsed_time', 
       'cost_before_tip', 'tip_pct', 'fees', 'avg_speed']].head(2).to_csv('csv/section2/1_10_taxis_new_columns.csv', index=False)
print("csv/section2/1_10_taxis_new_columns.csv נשמר")
print("\n")

print("💡 על lambda functions:")
print("  - פונקציות קטנות ואנונימיות")
print("  - יכולות לקבל מספר ארגומנטים")
print("  - מכילות רק ביטוי אחד (ערך החזרה)")
print("\n")

# ============================================================================
# 1.5 Sorting - מיון
# ============================================================================
print("\n1.11 Sorting - מיון")
print("=" * 80)

print("""
📝 מיון נתונים:
- sort_values() - מיון לפי ערכים
- nlargest() / nsmallest() - N הגדולים/קטנים ביותר
""")

print("1.12 מיון לפי מספר נוסעים (יורד) ואז pickup (עולה):")
print("📝 הסבר: sort_values() מאפשר:")
print("  - מיון לפי מספר עמודות (עמודה ראשונה, אחר כך שנייה, וכו')")
print("  - שליטה בכיוון המיון לכל עמודה (ascending=[False, True])")
print("  - מיון לפי אינדקס עם sort_index()")
sorted_taxis = taxis.sort_values(['passenger_count', 'pickup'], 
                                  ascending=[False, True])
print(sorted_taxis[['pickup', 'passenger_count', 'trip_distance']].head())
print("\n")

# שמירה ל-CSV
sorted_taxis[['pickup', 'passenger_count', 'trip_distance']].head().to_csv('csv/section2/1_12_sorted_taxis.csv', index=False)
print("csv/section2/1_12_sorted_taxis.csv נשמר")
print("\n")

print("1.13 3 הנסיעות הארוכות ביותר (elapsed_time):")
print("📝 הסבר: nlargest() ו-nsmallest() מאפשרים:")
print("  - למצוא את N הערכים הגדולים/קטנים ביותר")
print("  - יותר נוח מ-sort_values().head(N)")
print("  - שימושי למציאת outliers או ערכים קיצוניים")
longest_trips = taxis.nlargest(3, 'elapsed_time')
print(longest_trips[['pickup', 'dropoff', 'elapsed_time', 'trip_distance']])
print("\n")

# שמירה ל-CSV
longest_trips[['pickup', 'dropoff', 'elapsed_time', 'trip_distance']].to_csv('csv/section2/1_13_longest_trips.csv', index=False)
print("csv/section2/1_13_longest_trips.csv נשמר")
print("\n")

print("1.14 3 הנסיעות הקצרות ביותר:")
shortest_trips = taxis.nsmallest(3, 'elapsed_time')
print(shortest_trips[['pickup', 'dropoff', 'elapsed_time', 'trip_distance']])
print("\n")

# שמירה ל-CSV
shortest_trips[['pickup', 'dropoff', 'elapsed_time', 'trip_distance']].to_csv('csv/section2/1_14_shortest_trips.csv', index=False)
print("csv/section2/1_14_shortest_trips.csv נשמר")
print("\n")

# ============================================================================
# חלק 2: Working with the index - עבודה עם אינדקס
# ============================================================================
print("\n" + "=" * 80)
print("חלק 2: Working with the index - עבודה עם אינדקס")
print("=" * 80)

print("""
📝 עבודה עם אינדקס:
- set_index() - הגדרת עמודה כאינדקס
- sort_index() - מיון לפי אינדקס
- reset_index() - החזרת אינדקס למספרים רגילים
""")

# ============================================================================
# 2.1 Setting and sorting the index
# ============================================================================
print("\n2.1 Setting and sorting the index - הגדרת ומיון אינדקס")
print("=" * 80)

print("2.2 DataFrame לפני שינוי אינדקס:")
print(taxis.head(2))
print(f"אינדקס: {taxis.index}")
print("\n")

# הגדרת pickup כאינדקס
taxis = taxis.set_index('pickup')

print("2.3 DataFrame אחרי set_index('pickup'):")
print("📝 הסבר: set_index() מאפשר:")
print("  - להגדיר עמודה קיימת כאינדקס")
print("  - ליצור DatetimeIndex מתאריכים (שימושי ל-time series)")
print("  - לבצע חיתוך (slice) לפי תאריכים")
print(taxis.head(2))
print(f"סוג אינדקס: {type(taxis.index)}")
print("\n")

# שמירה ל-CSV
taxis.head(2).to_csv('csv/section2/2_3_taxis_with_datetime_index.csv', index=True)
print("csv/section2/2_3_taxis_with_datetime_index.csv נשמר")
print("\n")

# מיון לפי אינדקס
taxis = taxis.sort_index()

print("2.4 DataFrame אחרי sort_index():")
print("📝 הסבר: sort_index() מאפשר:")
print("  - למיין לפי האינדקס (שימושי ל-DatetimeIndex)")
print("  - למיין עמודות עם sort_index(axis=1)")
print("  - לשפר ביצועים של חיתוכים עתידיים")
print(taxis.head(2))
print("\n")

# שמירה ל-CSV
taxis.head(2).to_csv('csv/section2/2_4_taxis_sorted_index.csv', index=True)
print("csv/section2/2_4_taxis_sorted_index.csv נשמר")
print("\n")

print("💡 טיפ: sort_index(axis=1) - מיון עמודות לפי שם")
print("\n")

# ============================================================================
# 2.2 Selecting with datetime index
# ============================================================================
print("\n2.5 Selecting with datetime index - בחירה לפי תאריך")
print("=" * 80)

print("""
📝 בחירה לפי תאריך:
- אפשר לחתוך (slice) לפי תאריכים
- משתמשים ב-loc[] לבחירה
- DatetimeIndex מאפשר חיתוך אינטואיטיבי לפי תאריכים
""")

# יצירת DataFrame גדול יותר לדוגמה
taxis_large = taxis.copy()

print("2.6 בחירת טווח תאריכים:")
print("📝 הסבר: עם DatetimeIndex, ניתן לחתוך לפי תאריכים בצורה טבעית")
print("  - df['2019-10-23 07:45':'2019-10-23 08'] - כל השורות בטווח (כולל)")
print("  - יותר נוח ממיון ידני עם תנאים")
print("  - עובד גם עם תאריכים חלקיים: df['2019-10-23']")
print("# taxis['2019-10-23 07:45':'2019-10-23 08']")
# דוגמה (אם יש נתונים בטווח הזה)
if 'pickup' in taxis_large.columns:
    # יצירת דוגמה עם תאריכים
    taxis_large_example = taxis_large.head(3)
    taxis_large_example.to_csv('csv/section2/2_6_datetime_range_example.csv', index=False)
    print("csv/section2/2_6_datetime_range_example.csv נשמר")
print("\n")

print("2.7 בחירת יום ספציפי:")
print("📝 הסבר: loc[] עם תאריך בודד מחזיר את כל השורות מאותו יום/שעה")
print("  - df.loc['2019-10-23 08'] - כל השורות בשעה 08:00")
print("  - df.loc['2019-10-23'] - כל השורות ביום זה")
print("# taxis.loc['2019-10-23 08']")
if 'pickup' in taxis_large.columns:
    taxis_large_single = taxis_large.head(1)
    taxis_large_single.to_csv('csv/section2/2_7_datetime_single_example.csv', index=False)
    print("csv/section2/2_7_datetime_single_example.csv נשמר")
print("\n")

# ============================================================================
# 2.3 Resetting the index
# ============================================================================
print("\n2.8 Resetting the index - החזרת אינדקס")
print("=" * 80)

taxis = taxis.reset_index()

print("2.9 DataFrame אחרי reset_index():")
print("📝 הסבר: reset_index() מאפשר:")
print("  - להחזיר אינדקס מותאם למספרים רגילים (0, 1, 2...)")
print("  - לשמור את האינדקס הישן כעמודה עם drop=False")
print("  - שימושי לפני merge או concat")
print(taxis.head(2))
print(f"אינדקס: {taxis.index}")
print("\n")

# שמירה ל-CSV
taxis.head(2).to_csv('csv/section2/2_9_taxis_reset_index.csv', index=False)
print("csv/section2/2_9_taxis_reset_index.csv נשמר")
print("\n")

# ============================================================================
# חלק 3: Reshaping data - שינוי צורת הנתונים
# ============================================================================
print("\n" + "=" * 80)
print("חלק 3: Reshaping data - שינוי צורת הנתונים")
print("=" * 80)

# יצירת DataFrame לדוגמה - נתוני TSA
tsa_data = {
    'date': pd.date_range('2021-05-10', periods=5, freq='D'),
    '2021 Traveler Throughput': [1657722.0, 1315493.0, 1424664.0, 1743515.0, 1716561.0],
    '2020 Traveler Throughput': [215645, 163205, 176667, 234928, 250467],
    '2019 Traveler Throughput': [2512315, 2191387, 2343675, 2611324, 2664549]
}

tsa = pd.DataFrame(tsa_data)

print("\n3.1 DataFrame TSA התחלתי (wide format):")
print("📝 הסבר: Wide format = כל שנה בעמודה נפרדת")
print("  - נוח להצגה ולתצוגה")
print("  - קשה לניתוח סטטיסטי (צריך לבחור עמודות)")
print("  - לא מתאים ל-groupby או pivot")
print(tsa)
print("\n")

# שמירה ל-CSV
tsa.to_csv('csv/section2/3_1_tsa_wide_format.csv', index=False)
print("csv/section2/3_1_tsa_wide_format.csv נשמר")
print("\n")

# שינוי שמות עמודות
tsa = tsa.rename(columns=lambda x: x.lower().split()[0])

print("3.2 אחרי שינוי שמות עמודות:")
print("📝 הסבר: שינוי שמות עם lambda מאפשר:")
print("  - להחיל פונקציה על כל שם עמודה")
print("  - להסיר חלקים לא רצויים (כמו 'Traveler Throughput')")
print("  - ליצור שמות קצרים ונוחים")
print(tsa)
print("\n")

# שמירה ל-CSV
tsa.to_csv('csv/section2/3_2_tsa_renamed.csv', index=False)
print("csv/section2/3_2_tsa_renamed.csv נשמר")
print("\n")

# ============================================================================
# 3.1 Melting - המרה ל-long format
# ============================================================================
print("\n3.3 Melting - המרה ל-long format")
print("=" * 80)

print("""
📝 Melting:
- ממיר מ-wide format ל-long format
- id_vars - עמודות שנותרות קבועות
- var_name - שם העמודה החדשה (מהעמודות שנמסו)
- value_name - שם העמודה עם הערכים
""")

tsa_melted = tsa.melt(
    id_vars='date',  # עמודה שמזהה שורה
    var_name='year',  # שם העמודה החדשה
    value_name='travelers'  # שם העמודה עם הערכים
)

print("3.4 DataFrame אחרי melt (long format):")
print("📝 הסבר: Long format = כל תצפית בשורה נפרדת")
print("  - נוח לניתוח סטטיסטי (groupby, pivot)")
print("  - כל הערכים בעמודה אחת (value_name)")
print("  - עמודת מזהה (var_name) מציינת מאיפה הגיע הערך")
print(tsa_melted)
print("\n")

# שמירה ל-CSV
tsa_melted.to_csv('csv/section2/3_4_tsa_melted_long.csv', index=False)
print("csv/section2/3_4_tsa_melted_long.csv נשמר")
print("\n")

# תיקון התאריכים - החלפת השנה
tsa_melted = tsa_melted.assign(
    date=lambda x: pd.to_datetime(x.year.astype(str) + x.date.dt.strftime('-%m-%d'))
)

print("3.5 אחרי תיקון התאריכים:")
print("📝 הסבר: תיקון תאריכים מאפשר:")
print("  - לשלב מידע משנה אחת עם תאריכים משנה אחרת")
print("  - ליצור תאריכים מדויקים לפי השנה הנכונה")
print("  - לשמור על מבנה עקבי של הנתונים")
print(tsa_melted)
print("\n")

# שמירה ל-CSV
tsa_melted.to_csv('csv/section2/3_5_tsa_fixed_dates.csv', index=False)
print("csv/section2/3_5_tsa_fixed_dates.csv נשמר")
print("\n")

# מחיקת NaN
tsa_melted = tsa_melted.dropna()

print("3.6 אחרי מחיקת NaN:")
print("📝 הסבר: dropna() מאפשר:")
print("  - להסיר שורות עם ערכים חסרים")
print("  - לשלוט באיזה עמודות לבדוק (subset)")
print("  - לבחור אם להסיר שורות או עמודות (axis)")
print(tsa_melted)
print("\n")

# שמירה ל-CSV
tsa_melted.to_csv('csv/section2/3_6_tsa_no_nan.csv', index=False)
print("csv/section2/3_6_tsa_no_nan.csv נשמר")
print("\n")

# ============================================================================
# 3.2 Pivoting - המרה ל-wide format
# ============================================================================
print("\n3.7 Pivoting - המרה ל-wide format")
print("=" * 80)

print("""
📝 Pivoting:
- ממיר מ-long format ל-wide format
- index - מה יהיה בשורות
- columns - מה יהיה בעמודות
- values - הערכים בטבלה
""")

# יצירת נתונים לדוגמה
tsa_pivot_data = tsa_melted.copy()
tsa_pivot_data['day'] = tsa_pivot_data['date'].dt.day

tsa_pivoted = tsa_pivot_data.pivot(
    index='year',
    columns='day',
    values='travelers'
)

print("3.8 DataFrame אחרי pivot:")
print("📝 הסבר: pivot() מאפשר:")
print("  - להמיר מ-long format ל-wide format")
print("  - index = מה יהיה בשורות")
print("  - columns = מה יהיה בעמודות")
print("  - values = הערכים בטבלה")
print("  - ⚠️ דורש ערכים ייחודיים לכל צירוף index+columns")
print(tsa_pivoted)
print("\n")

# שמירה ל-CSV
tsa_pivoted.to_csv('csv/section2/3_8_tsa_pivoted.csv', index=True)
print("csv/section2/3_8_tsa_pivoted.csv נשמר")
print("\n")

# ============================================================================
# 3.3 Transposing - היפוך שורות ועמודות
# ============================================================================
print("\n3.9 Transposing - היפוך שורות ועמודות")
print("=" * 80)

print("3.10 DataFrame לפני transpose:")
print(tsa_pivoted)
print("\n")

print("3.11 DataFrame אחרי transpose (.T):")
print("📝 הסבר: transpose() (או .T) מאפשר:")
print("  - להפוך שורות לעמודות ולהפך")
print("  - שימושי כשצריך להציג נתונים בכיוון אחר")
print("  - שומר על כל הנתונים, רק משנה את המבנה")
print(tsa_pivoted.T)
print("\n")

# שמירה ל-CSV
tsa_pivoted.T.to_csv('csv/section2/3_11_tsa_transposed.csv', index=True)
print("csv/section2/3_11_tsa_transposed.csv נשמר")
print("\n")

# ============================================================================
# חלק 4: Aggregations and grouping - צירופים וקיבוץ
# ============================================================================
print("\n" + "=" * 80)
print("חלק 4: Aggregations and grouping - צירופים וקיבוץ")
print("=" * 80)

# יצירת נתונים לדוגמה
holidays_data = {
    'date': pd.to_datetime(['2019-01-01', '2019-05-27', '2019-07-04', 
                            '2019-09-02', '2019-11-28', '2019-12-25']),
    'holiday': ["New Year's Day", 'Memorial Day', 'July 4th', 
                'Labor Day', 'Thanksgiving', 'Christmas Day']
}

holidays = pd.DataFrame(holidays_data).set_index('date')

# הוספת עמודת holiday ל-tsa_melted
tsa_melted_holidays = tsa_melted.merge(
    holidays,
    left_on='date',
    right_index=True,
    how='left'
).sort_values('date')

print("\n4.1 DataFrame עם חגים:")
print("📝 הסבר: merge() מאפשר:")
print("  - לשלב נתונים מטבלאות שונות")
print("  - left_on/right_index = שילוב לפי עמודה ואינדקס")
print("  - how='left' = שומר כל השורות מהטבלה השמאלית")
print(tsa_melted_holidays.head(10))
print("\n")

# שמירה ל-CSV
tsa_melted_holidays.head(10).to_csv('csv/section2/4_1_tsa_with_holidays.csv', index=False)
print("csv/section2/4_1_tsa_with_holidays.csv נשמר")
print("\n")

# ============================================================================
# 4.1 Pivot tables - טבלאות ציר
# ============================================================================
print("\n4.2 Pivot tables - טבלאות ציר")
print("=" * 80)

print("""
📝 Pivot tables:
- דומה ל-pivot אבל עם פונקציות צירוף (aggfunc)
- index - שורות
- columns - עמודות
- values - ערכים לצירוף
- aggfunc - פונקציית צירוף (mean, sum, count, וכו')
""")

# יצירת נתונים מורכבים יותר
tsa_extended = tsa_melted_holidays.copy()
tsa_extended['holiday'] = tsa_extended['holiday'].fillna('Regular Day')

pivot_table = tsa_extended.pivot_table(
    index='year',
    columns='holiday',
    values='travelers',
    aggfunc='sum',
    fill_value=0
)

print("4.3 Pivot table - סכום נוסעים לפי שנה וחג:")
print("📝 הסבר: pivot_table() מאפשר:")
print("  - ליצור טבלת ציר עם פונקציות צירוף (sum, mean, count)")
print("  - לטפל בערכים כפולים (אם יש)")
print("  - fill_value = ערך למלא במקומות ריקים")
print(pivot_table)
print("\n")

# שמירה ל-CSV
pivot_table.to_csv('csv/section2/4_3_pivot_table_sum.csv', index=True)
print("csv/section2/4_3_pivot_table_sum.csv נשמר")
print("\n")

print("4.4 Pivot table עם מספר פונקציות:")
print("📝 הסבר: pivot_table() עם aggfunc=['sum', 'mean'] מאפשר:")
print("  - לחשב מספר מדדים שונים באותה טבלה")
print("  - ליצור MultiIndex בעמודות (sum, mean)")
print("  - לנתח נתונים מכמה זוויות בבת אחת")
pivot_table_multi = tsa_extended.pivot_table(
    index='year',
    columns='holiday',
    values='travelers',
    aggfunc=['sum', 'mean'],
    fill_value=0
)
print(pivot_table_multi)
print("\n")

# שמירה ל-CSV
pivot_table_multi.to_csv('csv/section2/4_4_pivot_table_multi.csv', index=True)
print("csv/section2/4_4_pivot_table_multi.csv נשמר")
print("\n")

# ============================================================================
# 4.2 Crosstabs - טבלאות צלב
# ============================================================================
print("\n4.5 Crosstabs - טבלאות צלב")
print("=" * 80)

print("""
📝 Crosstabs:
- דרך קלה ליצירת טבלת תדירות
- pd.cut() - יצירת קטגוריות (bins)
- pd.qcut() - יצירת קטגוריות לפי קוונטילים
""")

# יצירת קטגוריות לפי נפח תנועה
tsa_extended['travel_volume'] = pd.cut(
    tsa_extended['travelers'],
    bins=3,
    labels=['low', 'medium', 'high']
)

crosstab = pd.crosstab(
    index=tsa_extended['travel_volume'],
    columns=tsa_extended['year'],
    rownames=['travel_volume']
)

print("4.6 Crosstab - תדירות לפי נפח תנועה ושנה:")
print("📝 הסבר: crosstab() מאפשר:")
print("  - ליצור טבלת תדירות (contingency table) בקלות")
print("  - לבדוק קשרים בין משתנים קטגוריאליים")
print("  - pd.cut() יוצר קטגוריות לפי טווחים (bins)")
print("  - pd.qcut() יוצר קטגוריות לפי קוונטילים (שווה מספר תצפיות)")
print(crosstab)
print("\n")

# שמירה ל-CSV
crosstab.to_csv('csv/section2/4_6_crosstab.csv', index=True)
print("csv/section2/4_6_crosstab.csv נשמר")
print("\n")

# ============================================================================
# 4.3 Group by operations - פעולות קיבוץ
# ============================================================================
print("\n4.7 Group by operations - פעולות קיבוץ")
print("=" * 80)

print("""
📝 Group by:
- מאפשר לבצע חישובים על קבוצות של נתונים
- describe() - סטטיסטיקות סיכום לכל קבוצה
- agg() - מספר פונקציות צירוף
""")

print("4.8 Group by - describe לכל שנה:")
print("📝 הסבר: groupby().describe() מאפשר:")
print("  - לקבל סטטיסטיקות סיכום לכל קבוצה")
print("  - count, mean, std, min, 25%, 50%, 75%, max")
print("  - שימושי להשוואה בין קבוצות")
grouped_describe = tsa_extended.groupby('year')['travelers'].describe()
print(grouped_describe)
print("\n")

# שמירה ל-CSV
grouped_describe.to_csv('csv/section2/4_8_groupby_describe.csv', index=True)
print("csv/section2/4_8_groupby_describe.csv נשמר")
print("\n")

print("4.9 Group by - מספר פונקציות צירוף:")
print("📝 הסבר: agg() מאפשר:")
print("  - לבחור בדיוק אילו פונקציות צירוף לחשב")
print("  - יותר גמיש מ-describe()")
print("  - יכול לכלול פונקציות מותאמות אישית")
grouped_agg = tsa_extended.groupby('year')['travelers'].agg(['mean', 'std', 'min', 'max'])
print(grouped_agg)
print("\n")

# שמירה ל-CSV
grouped_agg.to_csv('csv/section2/4_9_groupby_agg.csv', index=True)
print("csv/section2/4_9_groupby_agg.csv נשמר")
print("\n")

print("4.10 Group by - פונקציות שונות לעמודות שונות:")
print("📝 הסבר: agg() עם מילון מאפשר:")
print("  - להגדיר פונקציות שונות לכל עמודה")
print("  - לחשב מספר מדדים באותו groupby")
print("  - ליצור MultiIndex בעמודות (כשיש מספר פונקציות)")
grouped_custom = tsa_extended.groupby('year').agg({
    'travelers': ['mean', 'sum'],
    'travel_volume': 'count'
})
print(grouped_custom)
print("\n")

# שמירה ל-CSV
grouped_custom.to_csv('csv/section2/4_10_groupby_custom_agg.csv', index=True)
print("csv/section2/4_10_groupby_custom_agg.csv נשמר")
print("\n")

print("4.11 Group by - קיבוץ לפי מספר עמודות:")
print("📝 הסבר: groupby() עם רשימה מאפשר קיבוץ לפי מספר משתנים")
print("  - יוצר MultiIndex בתוצאה")
print("  - שימושי לניתוח מורכב (למשל: שנה + נפח תנועה)")
print("  - כל צירוף של ערכים יוצר קבוצה נפרדת")
grouped_multi = tsa_extended.groupby(['year', 'travel_volume'], observed=True)['travelers'].mean()
print(grouped_multi)
print("\n")

# שמירה ל-CSV
grouped_multi.to_csv('csv/section2/4_11_groupby_multi.csv', index=True)
print("csv/section2/4_11_groupby_multi.csv נשמר")
print("\n")

# ============================================================================
# חלק 5: Time series - סדרות זמן
# ============================================================================
print("\n" + "=" * 80)
print("חלק 5: Time series - סדרות זמן")
print("=" * 80)

# הגדרת אינדקס תאריך
tsa_ts = tsa_extended.set_index('date').sort_index()

print("\n5.1 DataFrame עם אינדקס תאריך:")
print("📝 הסבר: set_index() עם עמודת תאריך יוצר DatetimeIndex")
print("  - מאפשר חיתוך לפי תאריכים")
print("  - sort_index() מסדר את הנתונים לפי זמן")
print("  - שימושי לניתוח time series")
print(tsa_ts.head())
print("\n")

# שמירה ל-CSV
tsa_ts.head().to_csv('csv/section2/5_1_tsa_datetime_index.csv', index=True)
print("csv/section2/5_1_tsa_datetime_index.csv נשמר")
print("\n")

# ============================================================================
# 5.1 Selecting based on date and time
# ============================================================================
print("\n5.2 Selecting based on date and time - בחירה לפי תאריך ושעה")
print("=" * 80)

print("""
📝 בחירה לפי תאריך:
- slice לפי תאריכים: df['2021-01-01':'2021-01-31']
- loc[] - בחירה מדויקת
- between_time() - בחירה לפי טווח שעות (בכל יום)
""")

print("5.3 בחירת טווח תאריכים:")
print("📝 הסבר: עם DatetimeIndex, ניתן לחתוך (slice) לפי תאריכים")
print("  - df['2021-05-10':'2021-05-12'] - כל השורות בין התאריכים (כולל)")
print("  - יותר נוח ממיון ידני לפי תנאים")
print("  - עובד גם עם loc[]: df.loc['2021-05-10':'2021-05-12']")
print("# tsa_ts['2021-05-10':'2021-05-12']")
if len(tsa_ts) > 0:
    date_range_example = tsa_ts.head(3)  # דוגמה
    date_range_example.to_csv('csv/section2/5_3_date_range_example.csv', index=True)
    print("csv/section2/5_3_date_range_example.csv נשמר")
print("\n")

print("5.4 בחירת יום ספציפי:")
print("📝 הסבר: loc[] עם תאריך בודד מחזיר את כל השורות מאותו יום")
print("  - שימושי לניתוח יומי")
print("  - אם יש מספר שורות באותו יום, מחזיר DataFrame")
print("# tsa_ts.loc['2021-05-10']")
if len(tsa_ts) > 0:
    single_date_example = tsa_ts.head(1)  # דוגמה
    single_date_example.to_csv('csv/section2/5_4_single_date_example.csv', index=True)
    print("csv/section2/5_4_single_date_example.csv נשמר")
print("\n")

# ============================================================================
# 5.2 Calculating change over time
# ============================================================================
print("\n5.5 Calculating change over time - חישוב שינויים לאורך זמן")
print("=" * 80)

print("""
📝 חישוב שינויים:
- diff() - הפרש מהשורה הקודמת
- diff(7) - הפרש מ-7 שורות קודם
- pct_change() - שינוי באחוזים
- shift() - הזזה של הנתונים
""")

tsa_ts = tsa_ts.assign(
    one_day_change=lambda x: x.travelers.diff(),
    seven_day_change=lambda x: x.travelers.diff(7),
    pct_change=lambda x: x.travelers.pct_change()
)

print("5.6 DataFrame עם חישוב שינויים:")
print("📝 הסבר: חישוב שינויים לאורך זמן מאפשר:")
print("  - diff() - לראות את ההפרש המוחלט מהשורה הקודמת")
print("  - diff(7) - לראות את ההפרש מ-7 ימים קודם (שימושי לזיהוי מגמות שבועיות)")
print("  - pct_change() - לראות את השינוי באחוזים (שימושי להשוואה בין תקופות)")
print("  - shift() - להזיז את הנתונים (שימושי לחישובי lag)")
print(tsa_ts[['travelers', 'one_day_change', 'seven_day_change', 'pct_change']].head(10))
print("\n")

# שמירה ל-CSV
tsa_ts[['travelers', 'one_day_change', 'seven_day_change', 'pct_change']].head(10).to_csv('csv/section2/5_6_time_changes.csv', index=True)
print("csv/section2/5_6_time_changes.csv נשמר")
print("\n")

# ============================================================================
# 5.3 Resampling - דגימה מחדש
# ============================================================================
print("\n5.7 Resampling - דגימה מחדש")
print("=" * 80)

print("""
📝 Resampling:
- מאפשר לצרף נתוני time series לתדירות חדשה
- 'D' - יומי, 'W' - שבועי, 'M' - חודשי, 'Q' - רבעוני, 'Y' - שנתי
- 'QE' - רבעון בסוף תקופה
""")

# יצירת נתונים מורחבים יותר לדוגמה
dates = pd.date_range('2021-01-01', periods=90, freq='D')
travelers = np.random.randint(1000000, 2000000, size=90)
tsa_resample = pd.DataFrame({
    'date': dates,
    'travelers': travelers
}).set_index('date')

print("5.8 Resampling - חודשי (ME):")
print("📝 הסבר: resample() מאפשר לצרף נתונים לתדירות חדשה")
print("  - 'ME' = חודשי (end of month)")
print("  - agg(['sum', 'mean', 'std']) - מספר פונקציות צירוף")
print("  - שימושי להפחתת רעש ולניתוח מגמות ארוכות טווח")
monthly = tsa_resample.resample('ME').agg(['sum', 'mean', 'std'])
print(monthly.head())
print("\n")

# שמירה ל-CSV
monthly.head().to_csv('csv/section2/5_8_resample_monthly.csv', index=True)
print("csv/section2/5_8_resample_monthly.csv נשמר")
print("\n")

print("5.9 Resampling - שבועי (W):")
print("📝 הסבר: resample('W') מצרף נתונים לשבועות")
print("  - 'W' = שבועי (end of week, Sunday)")
print("  - 'W-MON' = שבועי שמתחיל ביום שני")
print("  - sum() - סכום כל הערכים בשבוע")
weekly = tsa_resample.resample('W').sum()
print(weekly.head())
print("\n")

# שמירה ל-CSV
weekly.head().to_csv('csv/section2/5_9_resample_weekly.csv', index=True)
print("csv/section2/5_9_resample_weekly.csv נשמר")
print("\n")

# ============================================================================
# 5.4 Window calculations - חישובי חלון
# ============================================================================
print("\n5.10 Window calculations - חישובי חלון")
print("=" * 80)

print("""
📝 Window calculations:
- Rolling window - חלון נע (moving average)
- Expanding window - חלון מתרחב (cumulative)
- EWM - Exponentially Weighted Moving
""")

tsa_window = tsa_resample.assign(
    rolling_7d=lambda x: x.rolling('7D').travelers.mean(),  # ממוצע נע 7 ימים
    rolling_30d=lambda x: x.rolling('30D').travelers.mean(),  # ממוצע נע 30 ימים
    expanding_mean=lambda x: x.expanding().travelers.mean(),  # ממוצע מצטבר
    cumulative_sum=lambda x: x.expanding().travelers.sum()  # סכום מצטבר
)

print("5.11 DataFrame עם חישובי חלון:")
print("📝 הסבר: חישובי חלון מאפשרים:")
print("  - rolling('7D') - ממוצע נע על 7 ימים (מתעדכן כל יום)")
print("  - rolling('30D') - ממוצע נע על 30 ימים (מתעדכן כל יום)")
print("  - expanding() - ממוצע מצטבר (כל הנתונים מההתחלה עד היום)")
print("  - שימושי לזיהוי מגמות ולחיזוי")
print(tsa_window.head(10))
print("\n")

# שמירה ל-CSV
tsa_window.head(10).to_csv('csv/section2/5_11_window_calculations.csv', index=True)
print("csv/section2/5_11_window_calculations.csv נשמר")
print("\n")

print("💡 סוגי חלונות נוספים:")
print("  - ewm() - Exponentially Weighted Moving (משקל יותר לערכים אחרונים)")
print("  - rolling(window=7) - חלון נע לפי מספר שורות (לא לפי זמן)")
print("  - rolling(window='7D') - חלון נע לפי זמן (7 ימים)")
print("\n")

# ============================================================================
# חלק 6: דוגמאות מעשיות
# ============================================================================
print("\n" + "=" * 80)
print("חלק 6: דוגמאות מעשיות")
print("=" * 80)

# יצירת נתוני מטאוריטים לדוגמה
meteorites_data = {
    'name': ['Hoba', 'Cape York', 'Campo del Cielo', 'Canyon Diablo', 'Armanty'],
    'id': [11890, 5262, 5247, 5257, 2335],
    'nametype': ['Valid', 'Valid', 'Valid', 'Valid', 'Valid'],
    'recclass': ['Iron, IVB', 'Iron, IIIAB', 'Iron, IAB-MG', 'Iron, IAB-MG', 'Iron, IIIE'],
    'mass (g)': [60000000.0, 58200000.0, 50000000.0, 30000000.0, 28000000.0],
    'fall': ['Found', 'Found', 'Found', 'Found', 'Found'],
    'year': ['01/01/1920 12:00:00 AM', '01/01/1818 12:00:00 AM', 
             '12/22/1575 12:00:00 AM', '01/01/1891 12:00:00 AM', 
             '01/01/1898 12:00:00 AM']
}

meteorites = pd.DataFrame(meteorites_data)

print("\n6.1 DataFrame מטאוריטים התחלתי:")
print(meteorites)
print("\n")

print("6.2 ניקוי נתונים - שינוי שם עמודה, מחיקת עמודות, מיון:")
print("📝 הסבר: שרשרת פעולות (method chaining) מאפשרת:")
print("  - rename() - שינוי שמות עמודות")
print("  - drop() - מחיקת עמודות לא רלוונטיות")
print("  - sort_values() - מיון לפי ערכים")
print("  - כל פעולה מחזירה DataFrame חדש, כך שניתן לשרשר")
meteorites_clean = meteorites.rename(columns={'mass (g)': 'mass'})\
    .drop(columns=['nametype', 'recclass'])\
    .sort_values('mass', ascending=False)

print(meteorites_clean)
print("\n")

# שמירה ל-CSV
meteorites_clean.to_csv('csv/section2/6_2_meteorites_clean.csv', index=False)
print("csv/section2/6_2_meteorites_clean.csv נשמר")
print("\n")

print("6.3 עבודה עם אינדקס - set_index('id'):")
print("📝 הסבר: set_index() מאפשר להגדיר עמודה קיימת כאינדקס")
print("  - שימושי כשהעמודה היא מזהה ייחודי")
print("  - sort_index() מאפשר למיין לפי האינדקס")
print("  - מאפשר גישה מהירה לפי המזהה")
meteorites_indexed = meteorites_clean.set_index('id').sort_index()
print(meteorites_indexed)
print("\n")

# שמירה ל-CSV
meteorites_indexed.to_csv('csv/section2/6_3_meteorites_indexed.csv', index=True)
print("csv/section2/6_3_meteorites_indexed.csv נשמר")
print("\n")

print("6.4 בחירה לפי אינדקס:")
print("📝 הסבר: עם אינדקס מותאם, ניתן לחתוך (slice) לפי ערכי האינדקס")
print("  - loc[5247:5257] - כל השורות עם id בין 5247 ל-5257 (כולל)")
print("  - יותר נוח ממיון ידני")
print("# meteorites_indexed.loc[5247:5257]")
if len(meteorites_indexed) > 0:
    index_slice_example = meteorites_indexed.head(3)  # דוגמה
    index_slice_example.to_csv('csv/section2/6_4_index_slice_example.csv', index=True)
    print("csv/section2/6_4_index_slice_example.csv נשמר")
print("\n")

print("6.5 Group by - השוואה בין Found ו-Fell:")
print("📝 הסבר: groupby() מאפשר להשוות בין קבוצות שונות")
print("  - כאן: השוואה בין מטאוריטים שנמצאו (Found) לבין כאלה שנפלו (Fell)")
print("  - describe() נותן סטטיסטיקות סיכום לכל קבוצה")
print("  - שימושי לזיהוי הבדלים בין קבוצות")
# הוספת נתונים נוספים
meteorites_extended = meteorites_clean.copy()
meteorites_extended.loc[len(meteorites_extended)] = ['Test Meteor', 9999, 'Fell', 
                                                      '01/01/2000 12:00:00 AM', 1000.0]

grouped_fall = meteorites_extended.groupby('fall')['mass'].describe()
print(grouped_fall)
print("\n")

# שמירה ל-CSV
grouped_fall.to_csv('csv/section2/6_5_groupby_fall.csv', index=True)
print("csv/section2/6_5_groupby_fall.csv נשמר")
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
│ DATA CLEANING:                                                           │
│  • drop() - מחיקת עמודות/שורות                                         │
│  • rename() - שינוי שמות עמודות                                        │
│  • pd.to_datetime() - המרה לתאריכים                                    │
│  • assign() - יצירת עמודות חדשות                                       │
│  • sort_values() - מיון לפי ערכים                                      │
│  • nlargest() / nsmallest() - N הגדולים/קטנים ביותר                  │
│                                                                          │
│ WORKING WITH INDEX:                                                      │
│  • set_index() - הגדרת עמודה כאינדקס                                   │
│  • sort_index() - מיון לפי אינדקס                                       │
│  • reset_index() - החזרת אינדקס למספרים                                 │
│  • slice לפי תאריכים - df['2021-01-01':'2021-01-31']                   │
│                                                                          │
│ RESHAPING:                                                               │
│  • melt() - wide -> long format                                         │
│  • pivot() - long -> wide format                                        │
│  • pivot_table() - pivot עם פונקציות צירוף                              │
│  • .T - transpose (היפוך שורות ועמודות)                                │
│                                                                          │
│ AGGREGATIONS:                                                            │
│  • groupby() - קיבוץ נתונים                                             │
│  • pivot_table() - טבלאות ציר                                           │
│  • crosstab() - טבלאות צלב                                              │
│  • agg() - מספר פונקציות צירוף                                          │
│                                                                          │
│ TIME SERIES:                                                             │
│  • diff() - הפרש מהשורה הקודמת                                          │
│  • pct_change() - שינוי באחוזים                                        │
│  • resample() - דגימה מחדש (D, W, M, Q, Y)                             │
│  • rolling() - חלון נע                                                  │
│  • expanding() - חלון מתרחב                                            │
│  • between_time() - בחירה לפי טווח שעות                                │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ Section 2: Data Wrangling הושלם! 🎉")
print("=" * 80)

