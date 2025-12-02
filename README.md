# 📊 Pandas Data Handling - מדריך מקיף

פרויקט זה מכיל דוגמאות מקיפות ומפורטות לעבודה עם Pandas, הספרייה הפופולרית לעיבוד נתונים ב-Python.

## 📋 תוכן עניינים

- [התקנה](#התקנה)
- [מבנה הפרויקט](#מבנה-הפרויקט)
- [קבצים עיקריים](#קבצים-עיקריים)
- [תיקיות CSV](#תיקיות-csv)
- [הרצת הדוגמאות](#הרצת-הדוגמאות)
- [תיאור מפורט](#תיאור-מפורט)

---

## 🚀 התקנה

### דרישות מערכת
- Python 3.8 ומעלה
- pip (מנהל החבילות של Python)

### התקנת תלויות

1. **יצירת סביבה וירטואלית (מומלץ):**
```bash
python -m venv venv
```

2. **הפעלת הסביבה הווירטואלית:**
   - **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   - **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```

3. **התקנת החבילות:**
```bash
pip install -r requirements.txt
```

### החבילות המותקנות:
- `pandas==2.3.3` - ספריית Pandas לעיבוד נתונים
- `numpy==2.3.5` - ספריית NumPy לחישובים מספריים

---

## 📁 מבנה הפרויקט

```
pandas-data_handling/
│
├── pandas_series_dataframe_examples.py  # דוגמאות ליצירת Series ו-DataFrame
├── pandas_apply_examples.py             # דוגמאות ל-apply, map
├── pandas_merge_concat_examples.py      # דוגמאות ל-merge ו-concat
├── pandas_datetime_examples.py          # דוגמאות לעבודה עם תאריכים
│
├── csv/                                 # תיקיית קבצי CSV
│   ├── series_dataframe/                # קבצי CSV של דוגמאות Series/DataFrame
│   ├── applay/                         # קבצי CSV של דוגמאות apply
│   ├── marge/                          # קבצי CSV של דוגמאות merge/concat
│   └── datetime/                       # קבצי CSV של דוגמאות datetime
│
├── requirements.txt                    # רשימת החבילות הנדרשות
├── .gitignore                          # קבצים להתעלמות ב-Git
└── README.md                           # קובץ זה
```

---

## 📄 קבצים עיקריים

### 1. `pandas_series_dataframe_examples.py`
קובץ זה מכיל **17+ דוגמאות מקיפות** ליצירת Series ו-DataFrame ב-Pandas.

**תוכן הקובץ:**
- ✅ **חלק 1:** מבוא ל-Series
- ✅ **חלק 2:** יצירת Series מרשימה (4 דוגמאות)
  - Series פשוט
  - Series עם שם
  - Series עם אינדקס מותאם
  - Series עם מחרוזות
  
- ✅ **חלק 3:** יצירת Series מ-Dictionary (2 דוגמאות)
  - Dictionary פשוט
  - Dictionary עם סדר מותאם
  
- ✅ **חלק 4:** יצירת Series מ-NumPy Array (2 דוגמאות)
  - Array פשוט
  - Array עם אינדקס
  
- ✅ **חלק 5:** יצירת Series עם ערכים קבועים (2 דוגמאות)
  - ערך קבוע
  - Series עם NaN
  
- ✅ **חלק 6:** מבוא ל-DataFrame
- ✅ **חלק 7:** יצירת DataFrame מ-Dictionary (3 דוגמאות)
  - Dictionary פשוט
  - Dictionary עם אינדקס
  - Dictionary עם עמודות מסוימות
  
- ✅ **חלק 8:** יצירת DataFrame מרשימת Dictionaries (2 דוגמאות)
  - רשימת dictionaries
  - עם אינדקס מותאם
  
- ✅ **חלק 9:** יצירת DataFrame מרשימת רשימות (2 דוגמאות)
  - רשימת רשימות
  - עם אינדקס
  
- ✅ **חלק 10:** יצירת DataFrame מ-NumPy Array (2 דוגמאות)
  - Array דו-ממדי
  - עם אינדקס
  
- ✅ **חלק 11:** יצירת DataFrame מ-Series (2 דוגמאות)
  - מכמה Series
  - מ-Series בודד
  
- ✅ **חלק 12:** יצירת DataFrame ריק (2 דוגמאות)
  - עם עמודות מוגדרות
  - עם אינדקס מוגדר
  
- ✅ **חלק 13:** יצירת DataFrame עם ערכים קבועים (2 דוגמאות)
  - ערך קבוע
  - DataFrame עם NaN
  
- ✅ **חלק 14:** יצירת DataFrame עם סוגי נתונים שונים (2 דוגמאות)
  - מספרים ומחרוזות
  - DataFrame עם תאריכים
  
- ✅ **חלק 15:** דוגמאות מעשיות (3 דוגמאות)
  - טבלת עובדים
  - טבלת מכירות
  - Series של ציונים
  
- ✅ **חלק 16:** גישה לנתונים (2 דוגמאות)
  - גישה ל-Series
  - גישה ל-DataFrame
  
- ✅ **חלק 17:** תכונות בסיסיות (2 דוגמאות)
  - תכונות Series
  - תכונות DataFrame

**הרצה:**
```bash
python pandas_series_dataframe_examples.py
```

---

### 2. `pandas_apply_examples.py`
קובץ זה מכיל **34 דוגמאות מקיפות** לשימוש ב-`apply`, `map` ו-`applymap` ב-Pandas.

**תוכן הקובץ:**
- ✅ **חלק 1:** `apply` על Series (5 דוגמאות)
  - שימוש ב-lambda functions
  - פונקציות מותאמות אישית
  - קטגוריזציה ותנאים
  
- ✅ **חלק 2:** `apply` על DataFrame - עמודות (5 דוגמאות)
  - חישוב ממוצע, סכום
  - בדיקת סוגי נתונים
  - ספירת ערכים
  
- ✅ **חלק 3:** `apply` על DataFrame - שורות (5 דוגמאות)
  - חישובים על שורות
  - יצירת מחרוזות מותאמות
  - הוספת עמודות חדשות
  
- ✅ **חלק 4:** `apply` עם פרמטרים (2 דוגמאות)
  - העברת פרמטרים נוספים
  - חישובים מורכבים
  
- ✅ **חלק 5:** השוואה בין `apply`, `map`, `applymap` (3 דוגמאות)
  - מתי להשתמש בכל אחד
  - השוואת ביצועים
  
- ✅ **חלק 6:** דוגמאות מעשיות (7 דוגמאות)
  - חישוב שכר כולל
  - קטגוריזציה לפי ניסיון
  - יצירת ID ייחודי
  
- ✅ **חלק 7:** תנאים מורכבים (1 דוגמה)
  - חישוב העלאה בשכר
  
- ✅ **חלק 8:** טיפול בשגיאות (3 דוגמאות)
  - עיבוד נתונים מעורבים
  - טיפול בערכים לא תקינים
  
- ✅ **חלק 9:** מבנים מקוננים (3 דוגמאות)
  - עבודה עם רשימות בתוך DataFrames

**הרצה:**
```bash
python pandas_apply_examples.py
```

---

### 3. `pandas_merge_concat_examples.py`
קובץ זה מכיל **54 דוגמאות מקיפות** לשימוש ב-`merge` ו-`concat` ב-Pandas.

**תוכן הקובץ:**

#### 🔗 Merge (חלקים 1-10):
- ✅ **חלק 1:** מבוא ל-Merge (2 דוגמאות)
- ✅ **חלק 2:** Inner Join (2 דוגמאות)
  - שילוב רק שורות עם התאמה בשני DataFrames
  
- ✅ **חלק 3:** Left Join (1 דוגמה)
  - כל השורות מהטבלה השמאלית
  
- ✅ **חלק 4:** Right Join (1 דוגמה)
  - כל השורות מהטבלה הימנית
  
- ✅ **חלק 5:** Outer Join (1 דוגמה)
  - כל השורות משני DataFrames
  
- ✅ **חלק 6:** Cross Join (3 דוגמאות)
  - מכפלת כל השורות (Cartesian product)
  
- ✅ **חלק 7:** Merge עם עמודות שונות בשם (4 דוגמאות)
  - שימוש ב-`left_on` ו-`right_on`
  
- ✅ **חלק 8:** Merge לפי מספר עמודות (3 דוגמאות)
  - שילוב לפי מפתחות מרובים
  
- ✅ **חלק 9:** Merge לפי אינדקס (4 דוגמאות)
  - שימוש ב-`left_index` ו-`right_index`
  
- ✅ **חלק 10:** Merge עם suffixes (3 דוגמאות)
  - הבחנה בין עמודות עם אותו שם

#### 📊 Concat (חלקים 11-17):
- ✅ **חלק 11:** מבוא ל-Concat (2 דוגמאות)
- ✅ **חלק 12:** Concat Row-wise (2 דוגמאות)
  - חיבור שורות (axis=0)
  
- ✅ **חלק 13:** Concat Column-wise (3 דוגמאות)
  - חיבור עמודות (axis=1)
  
- ✅ **חלק 14:** Concat עם אינדקסים שונים (4 דוגמאות)
  - טיפול באינדקסים לא תואמים
  
- ✅ **חלק 15:** Concat עם keys (2 דוגמאות)
  - יצירת MultiIndex לזיהוי מקור
  
- ✅ **חלק 16:** Concat מספר DataFrames (4 דוגמאות)
  - חיבור 3+ DataFrames
  
- ✅ **חלק 17:** Concat עם Series (4 דוגמאות)
  - חיבור Series ל-DataFrame

#### 💼 דוגמאות מעשיות (חלקים 18-19):
- ✅ **חלק 18:** דוגמאות מעשיות - Merge (4 דוגמאות)
  - שילוב טבלאות עובדים ומחלקות
  
- ✅ **חלק 19:** דוגמאות מעשיות - Concat (5 דוגמאות)
  - איחוד נתוני מכירות מחודשים שונים

**הרצה:**
```bash
python pandas_merge_concat_examples.py
```

---

### 4. `pandas_datetime_examples.py`
קובץ זה מכיל **69+ דוגמאות מקיפות** לעבודה עם תאריכים ושעות ב-Pandas.

**תוכן הקובץ:**

- ✅ **חלק 1:** יצירת תאריכים ושעות
  - `pd.Timestamp`
  - `pd.to_datetime()`
  - `DatetimeIndex`
  
- ✅ **חלק 2:** חילוץ חלקי תאריך
  - `.year`, `.month`, `.day`
  - `.hour`, `.minute`, `.second`
  - `.dayofweek`, `.quarter`, `.weekofyear`
  
- ✅ **חלק 3:** פורמט תאריכים
  - `strftime()` - המרה למחרוזת
  - `strptime()` - המרה מתאריך
  
- ✅ **חלק 4:** Timedelta
  - חישוב הפרשי זמן
  - חיבור וחיסור תאריכים
  
- ✅ **חלק 5:** Timezone
  - `tz_localize()` - הוספת timezone
  - `tz_convert()` - המרת timezone
  
- ✅ **חלק 6:** בחירה וסינון לפי תאריך
  - סינון לפי שנה/חודש
  - בחירת טווח תאריכים
  
- ✅ **חלק 7:** Resampling
  - `resample()` - דגימה מחדש
  - דגימה יומית, שבועית, חודשית
  
- ✅ **חלק 8:** Window Functions
  - `rolling()` - חלון נע
  - `expanding()` - חלון מתרחב
  - `ewm()` - ממוצע נע מעריכי
  
- ✅ **חלק 9:** דוגמאות מעשיות
  - ניתוח נתוני מכירות לפי זמן
  - חישוב מגמות
  - ניתוח עונתי

**הרצה:**
```bash
python pandas_datetime_examples.py
```

---

## 📂 תיקיות CSV

כל דוגמה בקוד יוצרת קובץ CSV מתאים בתיקייה המתאימה:

### `csv/series_dataframe/`
מכיל **17+ קבצי CSV** המתאימים לדוגמאות ב-`pandas_series_dataframe_examples.py`

**דוגמאות לקבצים:**
- `2_1_series_from_list.csv` - Series מרשימה
- `3_1_series_from_dict.csv` - Series מ-Dictionary
- `7_1_dataframe_from_dict.csv` - DataFrame מ-Dictionary
- `15_1_employees_table.csv` - טבלת עובדים
- ועוד...

### `csv/applay/`
מכיל **34 קבצי CSV** המתאימים לדוגמאות ב-`pandas_apply_examples.py`

**דוגמאות לקבצים:**
- `1_1_series_initial.csv` - Series התחלתי
- `2_1_dataframe_initial.csv` - DataFrame התחלתי
- `5_3_map_comparison.csv` - השוואת map
- `6_1_employees_initial.csv` - טבלת עובדים
- ועוד...

### `csv/marge/`
מכיל **54+ קבצי CSV** המתאימים לדוגמאות ב-`pandas_merge_concat_examples.py`

**דוגמאות לקבצים:**
- `2_1_inner_join.csv` - תוצאות Inner Join
- `3_1_left_join.csv` - תוצאות Left Join
- `12_1_concat_row_wise.csv` - Concat שורות
- `18_1_employees.csv` - טבלת עובדים
- ועוד...

### `csv/datetime/`
מכיל **69+ קבצי CSV** המתאימים לדוגמאות ב-`pandas_datetime_examples.py`

**דוגמאות לקבצים:**
- `1_1_timestamp_single.csv` - Timestamp בודד
- `2_1_extract_year.csv` - חילוץ שנה
- `7_1_resample_daily.csv` - Resampling יומי
- ועוד...

---

## 🎯 הרצת הדוגמאות

### הרצת כל הקבצים:
```bash
# הפעלת הסביבה הווירטואלית (אם לא מופעלת)
venv\Scripts\activate  # Windows
# או
source venv/bin/activate  # Linux/Mac

# הרצת כל הדוגמאות
python pandas_series_dataframe_examples.py
python pandas_apply_examples.py
python pandas_merge_concat_examples.py
python pandas_datetime_examples.py
```

### הרצת קובץ בודד:
```bash
python pandas_apply_examples.py
```

---

## 📚 תיאור מפורט

### מה זה Pandas?

**Pandas** היא ספריית Python חזקה לעיבוד וניתוח נתונים. היא מספקת מבני נתונים מהירים, גמישים ומבוטאים שנועדו להפוך את העבודה עם נתונים "מבניים" (טבלאות) ו"סדרתיים" (time series) לקלה ואינטואיטיבית.

### למה הפרויקט הזה?

פרויקט זה נוצר כדי לספק:
- 📖 **מדריך מקיף** - דוגמאות מפורטות לכל הפונקציות הנפוצות
- 💡 **דוגמאות מעשיות** - שימושים אמיתיים מהעולם האמיתי
- 📊 **קבצי CSV** - כל דוגמה נשמרת לקובץ CSV לבדיקה עצמאית
- 🎓 **למידה שלב אחר שלב** - מהבסיס ועד לנושאים מתקדמים

### נושאים נלמדים:

1. **Apply, Map, Applymap**
   - מתי להשתמש בכל אחד
   - הבדלים בביצועים
   - שימוש מעשי

2. **Merge ו-Concat**
   - סוגי Join שונים
   - מתי להשתמש ב-Merge ומתי ב-Concat
   - טיפול במפתחות מרובים

3. **Date and Time**
   - עבודה עם תאריכים ושעות
   - חישובי זמן
   - ניתוח נתוני זמן

---

## 🔧 פתרון בעיות

### שגיאת Import
אם אתה מקבל שגיאת `ModuleNotFoundError`:
```bash
pip install -r requirements.txt
```

### שגיאת Encoding
אם יש בעיות עם תווים בעברית, ודא שהקובץ נשמר ב-UTF-8.

### שגיאת תיקיות
הקבצים יוצרים את התיקיות `csv/` אוטומטית. אם יש בעיה, צור אותן ידנית:
```bash
mkdir csv\applay csv\marge csv\datetime  # Windows
# או
mkdir -p csv/applay csv/marge csv/datetime  # Linux/Mac
```

---

## 📝 הערות חשובות

- ✅ כל הדוגמאות נבדקו ועובדות
- ✅ הקוד מעודכן לגרסת Pandas 2.3.3
- ✅ כל הדוגמאות נשמרות אוטומטית ל-CSV
- ✅ הקוד כולל הערות בעברית
- ✅ הקוד משתמש ב-`map` במקום `applymap` (deprecated)

---

## 🤝 תרומה

אם מצאת טעות או רוצה להוסיף דוגמאות, אתה מוזמן:
1. לפתוח Issue
2. ליצור Pull Request
3. לשלוח הערות

---

## 📄 רישיון

פרויקט זה נוצר למטרות לימוד. ניתן להשתמש בו בחופשיות.

---

## 🎓 משאבים נוספים

- [תיעוד רשמי של Pandas](https://pandas.pydata.org/docs/)
- [Pandas Tutorial](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html)
- [NumPy Documentation](https://numpy.org/doc/)

---

**נבנה עם ❤️ למטרות לימוד**

*עודכן לאחרונה: 2025*

