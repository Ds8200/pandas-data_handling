"""
============================================================================
סיכום מקיף - Section 1: Getting Started With Pandas
============================================================================
קובץ זה מסכם את כל הנושאים הבסיסיים של pandas:
- Anatomy of a DataFrame
- Creating DataFrames
- Inspecting the data
- Extracting subsets
- Calculating summary statistics
============================================================================
"""

import pandas as pd
import numpy as np
import os
import requests

# יצירת תיקיית csv/section1 אם היא לא קיימת
os.makedirs('csv/section1', exist_ok=True)

# ============================================================================
# חלק 1: Anatomy of a DataFrame (אנטומיה של DataFrame)
# ============================================================================
print("=" * 80)
print("חלק 1: Anatomy of a DataFrame (אנטומיה של DataFrame)")
print("=" * 80)

# יצירת DataFrame לדוגמה
meteorites_data = {
    'name': ['Aachen', 'Aarhus', 'Abee', 'Acapulco', 'Achiras'],
    'id': [1, 2, 6, 10, 370],
    'nametype': ['Valid', 'Valid', 'Valid', 'Valid', 'Valid'],
    'recclass': ['L5', 'H6', 'EH4', 'Acapulcoite', 'L6'],
    'mass (g)': [21.0, 720.0, 107000.0, 1914.0, 780.0],
    'fall': ['Fell', 'Fell', 'Fell', 'Fell', 'Fell'],
    'year': ['01/01/1880', '01/01/1951', '01/01/1952', '01/01/1976', '01/01/1902']
}

meteorites = pd.DataFrame(meteorites_data)

print("\n1.1 DataFrame מלא:")
print(meteorites)
print("\n")

# שמירה ל-CSV
meteorites.to_csv('csv/section1/1_1_meteorites_full.csv', index=False)
print("csv/section1/1_1_meteorites_full.csv נשמר")
print("\n")
"""output:
      name   id nametype      recclass  mass (g)   fall        year
0   Aachen    1    Valid           L5      21.0   Fell  01/01/1880
1   Aarhus    2    Valid           H6     720.0   Fell  01/01/1951
2     Abee    6    Valid          EH4  107000.0   Fell  01/01/1952
3  Acapulco   10    Valid  Acapulcoite    1914.0   Fell  01/01/1976
4   Achiras  370    Valid           L6     780.0   Fell  01/01/1902
"""

print("\n1.2 Series - עמודה אחת (name):")
print("📝 הסבר: Series היא עמודה אחת ב-DataFrame. ניתן לגשת אליה בשתי דרכים:")
print("  1. meteorites.name - גישה ישירה (כאשר שם העמודה תקין ב-Python)")
print("  2. meteorites['name'] - גישה עם סוגריים מרובעים (תמיד עובד)")
print(meteorites.name)
print("\n")

# שמירה ל-CSV
meteorites.name.to_csv('csv/section1/1_2_series_name.csv', index=True)
print("csv/section1/1_2_series_name.csv נשמר")
print("\n")
"""output:
0      Aachen
1      Aarhus
2        Abee
3    Acapulco
4     Achiras
Name: name, dtype: object
"""

print("\n1.3 Columns - שמות העמודות:")
print("📝 הסבר: columns הוא Index object שמכיל את כל שמות העמודות ב-DataFrame")
print("  - ניתן לגשת אליו כמו לרשימה: meteorites.columns[0] = 'name'")
print("  - ניתן להמיר לרשימה: meteorites.columns.tolist()")
print(meteorites.columns)
print("\n")

# שמירה ל-CSV - רשימת עמודות
pd.Series(meteorites.columns, name='columns').to_csv('csv/section1/1_3_columns.csv', index=False)
print("csv/section1/1_3_columns.csv נשמר")
print("\n")
"""output:
Index(['name', 'id', 'nametype', 'recclass', 'mass (g)', 'fall', 'year'], dtype='object')
"""

print("\n1.4 Index - האינדקס (תוויות השורות):")
print("📝 הסבר: index הוא Index object שמכיל את תוויות השורות")
print("  - ברירת מחדל: RangeIndex (0, 1, 2, 3, 4...)")
print("  - ניתן להגדיר אינדקס מותאם: set_index()")
print(meteorites.index)
print("\n")

# שמירה ל-CSV - רשימת אינדקס
pd.Series(meteorites.index, name='index').to_csv('csv/section1/1_4_index.csv', index=False)
print("csv/section1/1_4_index.csv נשמר")
print("\n")
"""output:
RangeIndex(start=0, stop=5, step=1)
"""

print("\n📝 הסבר מפורט:")
print("""
DataFrame הוא מבנה נתונים דו-ממדי ב-Pandas, דומה לטבלה או לגיליון אלקטרוני.

מבנה DataFrame:
- מורכב ממספר Series (עמודות) - כל Series היא עמודה אחת
- כל Series חולקת אינדקס משותף עם שאר ה-Series
- שמות ה-Series הופכים לשמות העמודות (columns)
- האינדקס (Index) מגדיר את תוויות השורות (rows)

דוגמה:
- meteorites.name - Series אחת (עמודת שמות)
- meteorites.columns - רשימת כל שמות העמודות
- meteorites.index - האינדקס (תוויות השורות, כאן: 0, 1, 2, 3, 4)
""")

# ============================================================================
# חלק 2: Creating DataFrames (יצירת DataFrames)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 2: Creating DataFrames (יצירת DataFrames)")
print("=" * 80)

print("\n2.1 יצירת DataFrame מקובץ CSV:")
print("# meteorites = pd.read_csv('../data/Meteorite_Landings.csv')")
print("# זה הדרך הכי נפוצה בעבודה אמיתית")
print("\n")

print("2.2 יצירת DataFrame מ-API (JSON):")
print("""
# דוגמה לקריאה מ-API:
# import requests
# 
# response = requests.get(
#     'https://moovitapp.com/api/route/result?token=1764591518940,9ea33caa-1292-48f7-8f29-aecf0f643628&offset=4',
#     params={'$limit': 50_000}
# )
# 
# if response.ok:
#     payload = response.json()
#     df = pd.DataFrame(payload)
#     df.head(3)
""")

print("\n2.3 שמירת DataFrame לקובץ CSV:")
print("# df.to_csv('data.csv')  # שומר את ה-DataFrame לקובץ CSV")
print("\n")

print("📝 הסבר:")
print("""
ניתן ליצור DataFrames ממקורות שונים:
1. קבצי CSV/Excel - pd.read_csv(), pd.read_excel()
2. JSON מ-API - pd.DataFrame(response.json())
3. מבני נתונים Python - מילונים, רשימות, וכו'
4. קבצי Parquet - pd.read_parquet()
""")

# דוגמה מעשית לקריאה מ-API:
import requests

url = "https://api.busnearby.co.il/geocode"

params = {
    "locale": "he",
    "query": "אופ"  # המחרוזת המקודדת %D7%90%D7%95%D7%A4 מתורגמת לעברית "אופ"
}

headers = {
    "accept": "*/*",
    "accept-language": "he,he-IL;q=0.9,en-US;q=0.8,en;q=0.7",
    "origin": "https://busnear.by",
    "referer": "https://busnear.by/",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "sec-ch-ua": '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "priority": "u=1, i"
}

response = requests.get(url, params=params, headers=headers)

if response.ok:
    payload = response.json()
    df = pd.DataFrame(payload)
    print(df.head(3))
    df.to_csv('data_moovit.csv', index=False)
else:
    print(f'Request was not successful and returned code: {response.status_code}.')


# ============================================================================
# חלק 3: Inspecting the data (בדיקה ראשונית של הנתונים)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 3: Inspecting the data (בדיקה ראשונית של הנתונים)")
print("=" * 80)

print("\n3.1 Shape - מספר שורות ועמודות:")
print(f"meteorites.shape = {meteorites.shape}")
print("תוצאה: (5, 7) - 5 שורות, 7 עמודות")
print("\n")

print("\n3.2 Columns - שמות העמודות:")
print("📝 הסבר: columns.tolist() ממיר את ה-Index object לרשימה רגילה ב-Python")
print("  - שימושי כשצריך לעבור על העמודות בלולאה")
print("meteorites.columns")
print(meteorites.columns.tolist())
print("\n")

# שמירה ל-CSV
pd.Series(meteorites.columns.tolist(), name='column_names').to_csv('csv/section1/3_2_columns_list.csv', index=False)
print("csv/section1/3_2_columns_list.csv נשמר")
print("\n")

print("\n3.3 Dtypes - סוגי הנתונים של כל עמודה:")
print("📝 הסבר: dtypes מציג את סוג הנתונים של כל עמודה")
print("  - int64 - מספרים שלמים")
print("  - float64 - מספרים עשרוניים")
print("  - object - מחרוזות או נתונים מעורבים")
print("  - datetime64 - תאריכים ושעות")
print("meteorites.dtypes")
print(meteorites.dtypes)
print("\n")

# שמירה ל-CSV
meteorites.dtypes.to_frame('dtype').to_csv('csv/section1/3_3_dtypes.csv', index=True)
print("csv/section1/3_3_dtypes.csv נשמר")
print("\n")
"""output:
name        object
id           int64
nametype    object
recclass    object
mass (g)   float64
fall        object
year        object
dtype: object
"""

print("\n3.4 Head - השורות הראשונות (ברירת מחדל: 5):")
print("📝 הסבר: head() מציג את 5 השורות הראשונות. ניתן להעביר מספר אחר: head(10)")
print("meteorites.head()")
print(meteorites.head())
print("\n")

# שמירה ל-CSV
meteorites.head().to_csv('csv/section1/3_4_head.csv', index=False)
print("csv/section1/3_4_head.csv נשמר")
print("\n")

print("\n3.5 Tail - השורות האחרונות (ברירת מחדל: 5):")
print("📝 הסבר: tail() מציג את 5 השורות האחרונות. שימושי לבדיקת סוף הנתונים")
print("meteorites.tail()")
print(meteorites.tail())
print("\n")

# שמירה ל-CSV
meteorites.tail().to_csv('csv/section1/3_5_tail.csv', index=False)
print("csv/section1/3_5_tail.csv נשמר")
print("\n")

print("\n3.6 Info - מידע כללי על ה-DataFrame:")
print("📝 הסבר: info() מציג מידע מפורט על ה-DataFrame:")
print("  - מספר שורות ועמודות")
print("  - שמות העמודות")
print("  - סוגי הנתונים")
print("  - מספר ערכים לא-ריקים (Non-Null Count)")
print("  - שימוש בזיכרון")
print("meteorites.info()")
meteorites.info()
print("\n")

# שמירה ל-CSV - מידע על העמודות
info_data = {
    'column': meteorites.columns.tolist(),
    'non_null_count': [meteorites[col].notna().sum() for col in meteorites.columns],
    'dtype': [str(dtype) for dtype in meteorites.dtypes]
}
pd.DataFrame(info_data).to_csv('csv/section1/3_6_info_summary.csv', index=False)
print("csv/section1/3_6_info_summary.csv נשמר")
print("\n")
"""output:
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 5 entries, 0 to 4
Data columns (total 7 columns):
 #   Column    Non-Null Count  Dtype  
---  ------    --------------  -----  
 0   name      5 non-null      object 
 1   id        5 non-null      int64  
 2   nametype  5 non-null      object 
 3   recclass  5 non-null      object 
 4   mass (g)  5 non-null      float64
 5   fall      5 non-null      object 
 6   year      5 non-null      object 
dtypes: float64(1), int64(1), object(5)
memory usage: 408.0+ bytes
"""

print("📝 הסבר:")
print("""
בדיקה ראשונית של הנתונים חשובה כדי להבין:
- כמה שורות ועמודות יש
- איזה סוגי נתונים יש בכל עמודה
- האם יש ערכים חסרים (NaN)
- כמה זיכרון ה-DataFrame תופס
""")

# ============================================================================
# חלק 4: Extracting subsets (הוצאת תת-סטים)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 4: Extracting subsets (הוצאת תת-סטים)")
print("=" * 80)

print("\n4.1 בחירת עמודות - דרך 1: כטיבוע (attribute):")
print("📝 הסבר: גישה ישירה לעמודה דרך נקודה (.) עובדת רק אם:")
print("  - שם העמודה תקין ב-Python (אין רווחים, לא מתחיל במספר)")
print("  - שם העמודה לא מתנגש עם שמות מתודות של DataFrame")
print("  - דוגמה: meteorites.name עובד, אבל meteorites['mass (g)'] לא יעבוד עם נקודה")
print("meteorites.name")
print(meteorites.name)
print("\n")

# שמירה ל-CSV
meteorites.name.to_csv('csv/section1/4_1_series_attribute.csv', index=True)
print("csv/section1/4_1_series_attribute.csv נשמר")
print("\n")

print("\n4.2 בחירת עמודות - דרך 2: עם סוגריים מרובעים:")
print("📝 הסבר: שימוש בסוגריים מרובעים מאפשר בחירת מספר עמודות. רשימה בתוך רשימה!")
print("meteorites[['name', 'mass (g)']]")
result_columns = meteorites[['name', 'mass (g)']]
print(result_columns)
print("\n")

# שמירה ל-CSV
result_columns.to_csv('csv/section1/4_2_selected_columns.csv', index=False)
print("csv/section1/4_2_selected_columns.csv נשמר")
print("\n")
"""output:
      name  mass (g)
0   Aachen      21.0
1   Aarhus     720.0
2     Abee  107000.0
3  Acapulco    1914.0
4   Achiras     780.0
"""

print("\n4.3 בחירת שורות - slice לפי אינדקס:")
print("📝 הסבר: slice לפי אינדקס עובד כמו ב-Python - [start:end] כולל start, לא כולל end")
print("  - meteorites[1:4] = שורות 1, 2, 3 (לא כולל 4)")
print("  - meteorites[:3] = 3 השורות הראשונות (0, 1, 2)")
print("  - meteorites[2:] = כל השורות מ-2 ואילך")
print("meteorites[1:4]  # שורות 1, 2, 3 (לא כולל 4)")
result_slice = meteorites[1:4]
print(result_slice)
print("\n")

# שמירה ל-CSV
result_slice.to_csv('csv/section1/4_3_slice_rows.csv', index=False)
print("csv/section1/4_3_slice_rows.csv נשמר")
print("\n")

print("\n4.4 Indexing עם iloc - לפי מיקום (position):")
print("📝 הסבר: iloc = integer location - גישה לפי מיקום מספרי (0, 1, 2...)")
print("  - שורות: 1:4 = שורות 1, 2, 3 (לא כולל 4)")
print("  - עמודות: [0, 3, 4] = עמודות 0, 3, 4")
print("meteorites.iloc[1:4, [0, 3, 4]]  # שורות 1-3, עמודות 0, 3, 4")
result_iloc = meteorites.iloc[1:4, [0, 3, 4]]
print(result_iloc)
print("\n")

# שמירה ל-CSV
result_iloc.to_csv('csv/section1/4_4_iloc_example.csv', index=False)
print("csv/section1/4_4_iloc_example.csv נשמר")
print("\n")
"""output:
      name      recclass  mass (g)
1   Aarhus           H6     720.0
2     Abee          EH4  107000.0
3  Acapulco  Acapulcoite    1914.0
"""

print("\n4.5 Indexing עם loc - לפי שם (label):")
print("📝 הסבר: loc = label location - גישה לפי שם/תווית")
print("  - שורות: 1:3 = שורות 1, 2, 3 (כולל 3! שונה מ-iloc)")
print("  - עמודות: 'mass (g)':'year' = כל העמודות מ-'mass (g)' עד 'year'")
print("meteorites.loc[1:3, 'mass (g)':'year']")
result_loc = meteorites.loc[1:3, 'mass (g)':'year']
print(result_loc)
print("\n")

# שמירה ל-CSV
result_loc.to_csv('csv/section1/4_5_loc_example.csv', index=False)
print("csv/section1/4_5_loc_example.csv נשמר")
print("\n")
"""output:
   mass (g)   fall        year
1     720.0   Fell  01/01/1951
2  107000.0   Fell  01/01/1952
3    1914.0   Fell  01/01/1976
"""

print("\n4.6 סינון עם Boolean Masks - תנאים:")
print("מציאת מטאוריטים עם מסה מעל 1000 גרם:")
mask = meteorites['mass (g)'] > 1000
print("mask = meteorites['mass (g)'] > 1000")
print(f"התוצאה: {mask.tolist()}")
print("\n")
print("meteorites[mask]:")
result_mask = meteorites[mask]
print(result_mask)
print("\n")

# שמירה ל-CSV
result_mask.to_csv('csv/section1/4_6_boolean_mask.csv', index=False)
print("csv/section1/4_6_boolean_mask.csv נשמר")
print("\n")

print("\n4.7 סינון עם מספר תנאים - שימוש ב-& (AND), | (OR), ~ (NOT):")
print("מציאת מטאוריטים עם מסה מעל 1000 גרם שסוגם Valid:")
print("⚠️ חשוב: חייבים לשים סוגריים סביב כל תנאי!")
result = meteorites[(meteorites['mass (g)'] > 1000) & (meteorites.nametype == 'Valid')]
print("meteorites[(meteorites['mass (g)'] > 1000) & (meteorites.nametype == 'Valid')]")
print(result)
print("\n")

# שמירה ל-CSV
result.to_csv('csv/section1/4_7_multiple_conditions.csv', index=False)
print("csv/section1/4_7_multiple_conditions.csv נשמר")
print("\n")

print("\n4.8 שימוש ב-query() - חלופה ל-Boolean masks:")
print("meteorites.query(\"`mass (g)` > 1000 and nametype == 'Valid'\")")
print("⚠️ שים לב: בעמודות עם רווחים צריך backticks (`)")
result_query = meteorites.query("`mass (g)` > 1000 and nametype == 'Valid'")
print(result_query)
print("\n")

# שמירה ל-CSV
result_query.to_csv('csv/section1/4_8_query_example.csv', index=False)
print("csv/section1/4_8_query_example.csv נשמר")
print("\n")

print("📝 הסבר:")
print("""
iloc vs loc:
- iloc = integer location - לפי מיקום (0, 1, 2...)
- loc = label location - לפי שם/תווית

Boolean Masks:
- משתמשים ב-& (AND), | (OR), ~ (NOT) - לא and, or, not!
- חייבים סוגריים סביב כל תנאי: (condition1) & (condition2)
- query() היא חלופה נוחה יותר לקריאה
""")

# ============================================================================
# חלק 5: Calculating summary statistics (חישוב סטטיסטיקות סיכום)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 5: Calculating summary statistics (חישוב סטטיסטיקות סיכום)")
print("=" * 80)

# יצירת DataFrame גדול יותר לדוגמאות סטטיסטיקה
larger_data = {
    'name': ['Aachen', 'Aarhus', 'Abee', 'Acapulco', 'Achiras', 'Allende', 'Jilin'],
    'mass (g)': [21.0, 720.0, 107000.0, 1914.0, 780.0, 2000000.0, 4000000.0],
    'fall': ['Fell', 'Fell', 'Fell', 'Fell', 'Fell', 'Fell', 'Fell'],
    'recclass': ['L5', 'H6', 'EH4', 'Acapulcoite', 'L6', 'CV3', 'H5']
}

meteorites_large = pd.DataFrame(larger_data)

print("\n5.1 Value counts - ספירת ערכים ייחודיים:")
print("📝 הסבר: value_counts() סופר כמה פעמים כל ערך מופיע. שימושי לניתוח תדירות")
print("meteorites_large.fall.value_counts()")
value_counts_result = meteorites_large.fall.value_counts()
print(value_counts_result)
print("\n")

# שמירה ל-CSV
value_counts_result.to_csv('csv/section1/5_1_value_counts.csv', index=True)
print("csv/section1/5_1_value_counts.csv נשמר")
print("\n")
"""output:
Fell    7
Name: fall, dtype: int64
"""

print("\n5.2 Value counts עם יחס חלקי (normalize=True):")
print("📝 הסבר: normalize=True מחזיר יחס חלקי (0.0 עד 1.0) במקום מספר מוחלט")
print("  - שימושי להשוואה בין קבוצות בגדלים שונים")
print("  - לדוגמה: 0.5 = 50% מהנתונים")
print("meteorites_large.value_counts(subset=['recclass', 'fall'], normalize=True)")
value_counts_norm = meteorites_large.value_counts(subset=['recclass', 'fall'], normalize=True)
print(value_counts_norm)
print("\n")

# שמירה ל-CSV
value_counts_norm.to_frame('proportion').to_csv('csv/section1/5_2_value_counts_normalized.csv', index=True)
print("csv/section1/5_2_value_counts_normalized.csv נשמר")
print("\n")

print("\n5.3 Mean - ממוצע:")
print("📝 הסבר: mean() מחשב את הממוצע האריתמטי")
print("  - רגיש ל-outliers (ערכים קיצוניים)")
print("  - אם יש NaN, הם מתעלמים מהחישוב")
print(f"meteorites_large['mass (g)'].mean() = {meteorites_large['mass (g)'].mean():.2f}")
print("\n")

# שמירה ל-CSV
pd.Series([meteorites_large['mass (g)'].mean()], name='mean', index=['mass (g)']).to_csv('csv/section1/5_3_mean.csv', index=True)
print("csv/section1/5_3_mean.csv נשמר")
print("\n")

print("\n5.4 Median - חציון (מדיאנה):")
print("📝 הסבר: median() מחזיר את הערך האמצעי (כשמסודרים בסדר עולה)")
print("  - יותר יציב ל-outliers מאשר mean")
print("  - אם יש מספר זוגי של ערכים, מחזיר ממוצע של שני הערכים האמצעיים")
print(f"meteorites_large['mass (g)'].median() = {meteorites_large['mass (g)'].median():.2f}")
print("⚠️ Median יותר יציב ל-outliers מאשר mean!")
print("\n")

# שמירה ל-CSV
pd.Series([meteorites_large['mass (g)'].median()], name='median', index=['mass (g)']).to_csv('csv/section1/5_4_median.csv', index=True)
print("csv/section1/5_4_median.csv נשמר")
print("\n")

print("\n5.5 Quantiles - קוונטילים:")
print("📝 הסבר: quantile() מחזיר את הערך שמתחתיו נמצא אחוז מסוים מהנתונים")
print("  - 0.5 = חציון (50% מהנתונים מתחתיו)")
print("  - 0.25 = רבעון תחתון (Q1)")
print("  - 0.75 = רבעון עליון (Q3)")
print("  - שימושי לזיהוי outliers ולניתוח התפלגות")
print("meteorites_large['mass (g)'].quantile([0.01, 0.05, 0.5, 0.95, 0.99])")
quantiles_result = meteorites_large['mass (g)'].quantile([0.01, 0.05, 0.5, 0.95, 0.99])
print(quantiles_result)
print("\n")

# שמירה ל-CSV
quantiles_result.to_csv('csv/section1/5_5_quantiles.csv', index=True)
print("csv/section1/5_5_quantiles.csv נשמר")
print("\n")
"""output:
0.01        21.00
0.05        21.00
0.50      1914.00
0.95   4000000.00
0.99   4000000.00
Name: mass (g), dtype: float64
"""

print("\n5.6 Max - הערך המקסימלי:")
print("📝 הסבר: max() מחזיר את הערך הגדול ביותר בעמודה")
print("  - שימושי לזיהוי ערכים קיצוניים")
print("  - עובד על עמודות מספריות")
print(f"meteorites_large['mass (g)'].max() = {meteorites_large['mass (g)'].max():.2f}")
print("\n")

# שמירה ל-CSV
pd.Series([meteorites_large['mass (g)'].max()], name='max', index=['mass (g)']).to_csv('csv/section1/5_6_max.csv', index=True)
print("csv/section1/5_6_max.csv נשמר")
print("\n")

print("\n5.7 מציאת השורה עם הערך המקסימלי:")
print("📝 הסבר: idxmax() מחזיר את האינדקס של הערך המקסימלי")
print("  - משתמשים ב-loc[] כדי לקבל את כל השורה")
print("  - שימושי למציאת פרטים מלאים על הערך הקיצוני")
print("meteorites_large.loc[meteorites_large['mass (g)'].idxmax()]")
max_row = meteorites_large.loc[meteorites_large['mass (g)'].idxmax()]
print(max_row)
print("\n")

# שמירה ל-CSV
max_row.to_frame().T.to_csv('csv/section1/5_7_max_row.csv', index=False)
print("csv/section1/5_7_max_row.csv נשמר")
print("\n")
"""output:
name          Jilin
mass (g)    4000000.0
fall            Fell
recclass         H5
Name: 6, dtype: object
"""

print("\n5.8 Nunique - מספר ערכים ייחודיים:")
print("📝 הסבר: nunique() סופר כמה ערכים שונים יש בעמודה")
print("  - שימושי לבדיקת מגוון הנתונים")
print("  - עובד על כל סוגי הנתונים (מספריים, טקסט, וכו')")
print(f"meteorites_large.recclass.nunique() = {meteorites_large.recclass.nunique()}")
print("\n")

# שמירה ל-CSV
pd.Series([meteorites_large.recclass.nunique()], name='nunique', index=['recclass']).to_csv('csv/section1/5_8_nunique.csv', index=True)
print("csv/section1/5_8_nunique.csv נשמר")
print("\n")

print("\n5.9 Unique - רשימת ערכים ייחודיים:")
print("📝 הסבר: unique() מחזיר מערך של כל הערכים הייחודיים (ללא כפילויות)")
print("  - שימושי לראות את כל הקטגוריות האפשריות")
print("  - התוצאה היא numpy array, לא Series")
print("meteorites_large.recclass.unique()")
unique_values = meteorites_large.recclass.unique()
print(unique_values)
print("\n")

# שמירה ל-CSV
pd.Series(unique_values, name='unique_values').to_csv('csv/section1/5_9_unique.csv', index=False)
print("csv/section1/5_9_unique.csv נשמר")
print("\n")
"""output:
['L5' 'H6' 'EH4' 'Acapulcoite' 'L6' 'CV3' 'H5']
"""

print("\n5.10 Describe - סטטיסטיקות סיכום לכל העמודות:")
print("📝 הסבר: describe() נותן סיכום סטטיסטי. include='all' כולל גם עמודות לא-מספריות")
print("meteorites_large.describe(include='all')")
describe_result = meteorites_large.describe(include='all')
print(describe_result)
print("\n")

# שמירה ל-CSV
describe_result.to_csv('csv/section1/5_10_describe_all.csv', index=True)
print("csv/section1/5_10_describe_all.csv נשמר")
print("\n")
"""output:
        name  mass (g)   fall recclass
count      7       7.0      7        7
unique     7       NaN      1        7
top     Aachen     NaN    Fell      L5
freq       1       NaN      7        1
mean     NaN  873062.0    NaN      NaN
std      NaN  1634240.0    NaN      NaN
min      NaN      21.0    NaN      NaN
25%      NaN     750.0    NaN      NaN
50%      NaN    1914.0    NaN      NaN
75%      NaN  107000.0    NaN      NaN
max      NaN 4000000.0    NaN      NaN
"""

print("📝 הסבר:")
print("""
סטטיסטיקות חשובות:
- mean() - ממוצע (רגיש ל-outliers)
- median() - חציון (יותר יציב)
- quantile() - קוונטילים (25%, 50%, 75%, וכו')
- max(), min() - ערכים קיצוניים
- value_counts() - ספירת תדירות
- nunique() - מספר ערכים ייחודיים
- describe() - סיכום כללי (רק עמודות מספריות בברירת מחדל)

⚠️ NaN ב-describe מציין:
- עבור עמודות מספריות: אין ערכים קטגוריאליים
- עבור עמודות קטגוריאליות: אין ערכים מספריים
""")

# ============================================================================
# חלק 6: דוגמאות מעשיות (תרגילים)
# ============================================================================
print("\n" + "=" * 80)
print("חלק 6: דוגמאות מעשיות (תרגילים)")
print("=" * 80)

# יצירת DataFrame לדוגמה - נתוני מוניות
taxis_data = {
    'vendorid': [2, 1, 2, 2, 2],
    'trip_distance': [7.93, 2.00, 1.36, 1.00, 1.96],
    'fare_amount': [29.5, 10.5, 9.5, 13.0, 10.5],
    'tip_amount': [7.98, 0.00, 2.00, 4.32, 0.50],
    'tolls_amount': [6.12, 0.00, 0.00, 0.00, 0.00],
    'total_amount': [47.90, 12.30, 15.80, 21.62, 15.30]
}

taxis = pd.DataFrame(taxis_data)

print("\n6.1 יצירת DataFrame וצפייה ב-5 השורות הראשונות:")
print("📝 הסבר: head() מציג את 5 השורות הראשונות (ברירת מחדל)")
print("  - שימושי לבדיקה ראשונית של הנתונים")
print("  - ניתן להעביר מספר אחר: head(10) יציג 10 שורות")
print("taxis = pd.read_csv('../data/2019_Yellow_Taxi_Trip_Data.csv')")
print("taxis.head()")
print(taxis.head())
print("\n")

# שמירה ל-CSV
taxis.head().to_csv('csv/section1/6_1_taxis_head.csv', index=False)
print("csv/section1/6_1_taxis_head.csv נשמר")
print("\n")

print("\n6.2 מציאת הממדים (שורות ועמודות):")
print("📝 הסבר: shape מחזיר tuple של (מספר שורות, מספר עמודות)")
print("  - שימושי להבנת גודל הנתונים")
print("  - shape[0] = מספר שורות, shape[1] = מספר עמודות")
print(f"taxis.shape = {taxis.shape}")
print(f"מספר שורות: {taxis.shape[0]}, מספר עמודות: {taxis.shape[1]}")
print("\n")

# שמירה ל-CSV
pd.DataFrame({'dimension': ['rows', 'columns'], 'count': [taxis.shape[0], taxis.shape[1]]}).to_csv('csv/section1/6_2_taxis_shape.csv', index=False)
print("csv/section1/6_2_taxis_shape.csv נשמר")
print("\n")

print("\n6.3 חישוב סטטיסטיקות סיכום על עמודות כספיות:")
print("📝 הסבר: describe() על עמודות מספריות נותן: count, mean, std, min, 25%, 50%, 75%, max")
print("taxis[['fare_amount', 'tip_amount', 'tolls_amount', 'total_amount']].describe()")
taxis_describe = taxis[['fare_amount', 'tip_amount', 'tolls_amount', 'total_amount']].describe()
print(taxis_describe)
print("\n")

# שמירה ל-CSV
taxis_describe.to_csv('csv/section1/6_3_taxis_describe.csv', index=True)
print("csv/section1/6_3_taxis_describe.csv נשמר")
print("\n")

print("\n6.4 מציאת התשלום עבור הנסיעה הארוכה ביותר:")
print("📝 הסבר: שילוב של idxmax() ו-loc[] מאפשר למצוא את כל הפרטים על השורה עם הערך המקסימלי")
print("  - idxmax() מוצא את האינדקס של הערך המקסימלי")
print("  - loc[] מאפשר לבחור עמודות ספציפיות מהשורה")
print("taxis.loc[taxis.trip_distance.idxmax(), ['fare_amount', 'tip_amount', 'tolls_amount', 'total_amount']]")
max_distance_idx = taxis.trip_distance.idxmax()
result = taxis.loc[max_distance_idx, ['fare_amount', 'tip_amount', 'tolls_amount', 'total_amount']]
print(result)
print("\n")

# שמירה ל-CSV
result.to_frame().T.to_csv('csv/section1/6_4_max_distance_payment.csv', index=False)
print("csv/section1/6_4_max_distance_payment.csv נשמר")
print("\n")

# ============================================================================
# סיכום כללי
# ============================================================================
print("\n" + "=" * 80)
print("סיכום כללי - נקודות חשובות")
print("=" * 80)
print("""
┌─────────────────────────────────────────────────────────────────────────┐
│ נקודות חשובות לזכור:                                                    │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│ 1. מבני נתונים:                                                         │
│    - Series = עמודה אחת עם אינדקס                                       │
│    - DataFrame = מספר Series (טבלה דו-ממדית)                            │
│    - Index = תוויות השורות                                               │
│                                                                          │
│ 2. Indexing:                                                             │
│    - iloc[] = לפי מיקום (0, 1, 2...)                                    │
│    - loc[] = לפי שם/תווית                                                │
│                                                                          │
│ 3. Boolean Masks:                                                        │
│    - משתמשים ב-& (AND), | (OR), ~ (NOT)                                 │
│    - לא and, or, not!                                                    │
│    - חייבים סוגריים סביב כל תנאי: (cond1) & (cond2)                     │
│                                                                          │
│ 4. סטטיסטיקות:                                                           │
│    - mean() רגיש ל-outliers                                              │
│    - median() יותר יציב                                                  │
│    - describe() נותן סיכום כללי                                          │
│                                                                          │
│ 5. בדיקה ראשונית:                                                       │
│    - shape - ממדים                                                       │
│    - dtypes - סוגי נתונים                                                │
│    - info() - מידע כללי + ערכים חסרים                                    │
│    - head() / tail() - הצגת שורות                                        │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
""")

print("\n✅ Section 1 Complete! 🎉")
print("=" * 80)

