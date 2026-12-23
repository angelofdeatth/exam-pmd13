import copy, json, os, re, shutil, subprocess, sys

SURNAME = "Gladkov"     # <-- фамилия
GROUP   = "4-ИП-2-23"        # <-- ВПИШИ СВОЮ ГРУППУ (напр. ИВТ-22)
BASE    = "Практика_01.ipynb"

TICKETS = {
 "01":("Основы Python",50,79,11,7),      "02":("Веб-дизайн",55,86,10,11),
 "03":("Робототехника",60,61,9,8),       "04":("Базы данных",50,82,10,14),
 "05":("Компьютерная графика",55,59,6,12),"06":("Веб-разработка",60,70,16,7),
 "07":("Анализ данных",50,87,10,10),     "08":("Основы Java",55,76,14,6),
 "09":("Тестирование ПО",60,63,8,10),    "10":("Мобильная разработка",50,70,15,10),
 "11":("Сетевые технологии",55,67,16,14),"12":("Трёхмерная графика",60,71,9,11),
 "13":("Алгоритмы",50,63,9,5),           "14":("Цифровая фотография",55,61,13,9),
 "15":("Основы Linux",60,76,15,5),       "16":("Проектирование интерфейсов",50,72,13,14),
 "17":("Программирование на C++",55,86,13,8),"18":("Электроника",60,87,15,14),
 "19":("Разработка игр",50,73,10,12),    "20":("Видеомонтаж",55,68,7,3),
 "21":("Компьютерная анимация",60,77,14,8),
}
BEST_RU = {'tree3':'дерево глубины 3','tree5':'дерево глубины 5','lr':'логистическая регрессия'}

def src(t): return t.splitlines(keepends=True)

CODE1 = """df = pd.read_csv(file)
print(df.head()); print(df.dtypes); print(df.isnull().sum())
print("Повторов:", df.duplicated().sum())
df = df.drop_duplicates().reset_index(drop=True)
df['homework'] = df['homework'].fillna(df['homework'].mean())
print(df.duplicated().sum()); print(df.isnull().sum())"""

def code2(th): return f"""mean_att = df['attendance'].mean(); max_hours = df['study_hours'].max()
passed_count = int(df['passed'].sum()); passed_pct = passed_count/len(df)*100
print(f"Средняя посещаемость: {{mean_att:.2f}}%"); print(f"Максимум часов: {{max_hours}}")
print(f"Сдали: {{passed_count}} ({{passed_pct:.2f}}%)")
low = df[df['attendance'] < {th}]
print(low['student_id'].tolist()); print("Их количество:", len(low))"""

CODE3 = """fig, ax = plt.subplots(1, 2, figsize=(12, 5))
ax[0].hist(df['attendance'], bins=15, color='skyblue', edgecolor='black')
ax[0].set_title('Посещаемость'); ax[0].set_xlabel('%'); ax[0].set_ylabel('Студенты')
c = df['passed'].value_counts().sort_index()
ax[1].bar(['Не сдал','Сдал'], c.values, color=['#9ecae1','#fc9272'])
ax[1].set_title('Результат'); ax[1].set_xlabel('Итог'); ax[1].set_ylabel('Студенты')
plt.tight_layout(); plt.show()"""

CODE4A = """from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
group_data = df[['attendance', 'study_hours']].copy()
scaled = StandardScaler().fit_transform(group_data)
km = KMeans(n_clusters=3, n_init=10, random_state=42)
group_data['cluster'] = km.fit_predict(scaled)
print(group_data['cluster'].value_counts())
summary = group_data.groupby('cluster')['attendance'].mean()
print(summary)"""

CODE4B = """from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
source = pd.read_csv(file).drop_duplicates()
features = ['attendance', 'homework', 'study_hours']
X = source[features]; y = source['passed']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42)
imputer = SimpleImputer(strategy='mean'); scaler = StandardScaler()
train = scaler.fit_transform(imputer.fit_transform(X_train))
test = scaler.transform(imputer.transform(X_test))
tree3 = DecisionTreeClassifier(max_depth=3, random_state=42)
tree3.fit(train, y_train)"""

CODE5A = """tree5 = DecisionTreeClassifier(max_depth=5, random_state=42)
tree5.fit(train, y_train)
lr = LogisticRegression(max_iter=1000); lr.fit(train, y_train)
models = {'tree3': tree3, 'tree5': tree5, 'lr': lr}
scores = {}
for name, model in models.items():
    prediction = model.predict(test)
    scores[name] = accuracy_score(y_test, prediction)
    print(name, scores[name])"""

def code5b(att,hw,hrs,best): return f"""student = pd.DataFrame([[{att}, {hw}, {hrs}]], columns=features)
prepared = scaler.transform(imputer.transform(student))
best = models['{best}']
result = best.predict(prepared)[0]
print('Прогноз', result)"""

def metrics(csv, th, att, hw, hrs):
    import pandas as pd
    from sklearn.preprocessing import StandardScaler
    from sklearn.cluster import KMeans
    from sklearn.model_selection import train_test_split
    from sklearn.impute import SimpleImputer
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score
    df = pd.read_csv(csv).drop_duplicates().reset_index(drop=True)
    df['homework'] = df['homework'].fillna(df['homework'].mean())
    mean_att = df['attendance'].mean(); mean_hours = df['study_hours'].mean()
    max_hours = df['study_hours'].max()
    passed = int(df['passed'].sum()); pct = passed/len(df)*100; n_total = len(df)
    low = df[df['attendance'] < th]; n_low = len(low); ids = low['student_id'].tolist()
    gd = df[['attendance','study_hours']].copy()
    lab = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(StandardScaler().fit_transform(gd))
    sizes = pd.Series(lab).value_counts().sort_index()
    sm = gd.assign(c=lab).groupby('c')['attendance'].mean()
    worst = int(sm.idxmin()); worst_mean = sm.min()
    source = pd.read_csv(csv).drop_duplicates()
    feats = ['attendance','homework','study_hours']
    Xtr,Xte,ytr,yte = train_test_split(source[feats],source['passed'],test_size=0.25,stratify=source['passed'],random_state=42)
    imp = SimpleImputer(strategy='mean'); scl = StandardScaler()
    tr = scl.fit_transform(imp.fit_transform(Xtr)); te = scl.transform(imp.transform(Xte))
    m = {'tree3':DecisionTreeClassifier(max_depth=3,random_state=42),
         'tree5':DecisionTreeClassifier(max_depth=5,random_state=42),
         'lr':LogisticRegression(max_iter=1000)}
    sco = {}
    for k,v in m.items(): v.fit(tr,ytr); sco[k]=accuracy_score(yte,v.predict(te))
    best = max(sco,key=sco.get); bacc = sco[best]
    res = int(m[best].predict(scl.transform(imp.transform(pd.DataFrame([[att,hw,hrs]],columns=feats))))[0])
    return dict(mean_att=mean_att,mean_hours=mean_hours,max_hours=max_hours,passed=passed,pct=pct,
                n_total=n_total,n_low=n_low,ids=ids,sizes=sizes.to_dict(),worst=worst,worst_mean=worst_mean,
                best=best,bacc=bacc,res=res)

def conclusion(M, att, hw, hrs):
    orient = "достигнут" if M['bacc'] >= 0.75 else "не достигнут"
    pred = "успешную сдачу (passed = 1)" if M['res']==1 else "несдачу (passed = 0)"
    if att >= M['mean_att']:
        zone = f"в «зелёной» зоне по посещаемости ({att}% — выше среднего {M['mean_att']:.0f}%)"
    else:
        zone = f"в рисковой зоне по посещаемости ({att}% — ниже среднего {M['mean_att']:.0f}%)"
    if hrs >= M['mean_hours']:
        hour = f"имеет хорошие часы подготовки ({hrs} ч, среднее {M['mean_hours']:.0f} ч)"
    else:
        hour = f"имеет низкие часы подготовки ({hrs} ч при среднем {M['mean_hours']:.0f} ч)"
    if hw >= 15:   hwtxt = f"число выполненных работ высокое ({hw} из 20)"
    elif hw >= 10: hwtxt = f"число выполненных работ ({hw} из 20) среднее"
    else:          hwtxt = f"число выполненных работ низкое ({hw} из 20)"
    if M['res'] == 1:
        if M['bacc'] >= 0.75 and att >= M['mean_att']:
            rec = (f"студент находится {zone} и {hour}, но {hwtxt} — стоит предложить "
                   f"факультативную консультацию по выполнению практических заданий, чтобы закрепить "
                   f"результат; срочная помощь не требуется")
        elif M['bacc'] >= 0.75:
            rec = (f"прогноз положительный, однако {zone} и {hour}; рекомендована контрольная "
                   f"консультация для подтверждения результата")
        else:
            rec = (f"точность модели ниже ориентира, прогноз оценочный; несмотря на благоприятный "
                   f"прогноз, рекомендована контрольная консультация")
    else:
        rec = (f"прогноз отрицательный: {zone}, {hour}, {hwtxt}; необходима срочная консультация "
               f"и план увеличения часов подготовки")
    return (f"Лучшая модель — {BEST_RU[M['best']]} (Accuracy ≈ {M['bacc']:.2f}), ориентир ≥ 0,75 "
            f"{orient}. Для нового студента (посещаемость {att}%, {hw} работ, {hrs} ч подготовки) "
            f"модель предсказывает {pred}. Рекомендация преподавателю: {rec}. Студентам из кластера "
            f"{M['worst']} с низкой средней посещаемостью (≈{M['worst_mean']:.0f}%) консультации нужны "
            f"в приоритетном порядке.")

# сносим старые результатные папки (NN_Gladkov и NN_Фамилия), исходные NN колледжа не трогаем
for d in list(os.listdir('.')):
    if os.path.isdir(d) and re.fullmatch(rf'\d{{2}}_({re.escape(SURNAME)}|Фамилия)', d):
        shutil.rmtree(d); print("Удалено:", d)

with open(BASE, encoding="utf-8") as f: base = json.load(f)

for num,(course,th,att,hw,hrs) in TICKETS.items():
    csv = f"{num}/data.csv"
    if not os.path.exists(csv): print(f"ПРОПУСК {num}: нет {csv}"); continue
    M = metrics(csv, th, att, hw, hrs); nb = copy.deepcopy(base)
    for c in nb["cells"]:
        s = "".join(c["source"])
        if c["cell_type"] == "markdown":
            s = s.replace("01 · Основы Python", f"{num} · {course}")
            s = s.replace("впишите свои данные", f"{SURNAME}, группа: {GROUP}")
            s = s.replace("строго ниже 50%", f"строго ниже {th}%")
            s = s.replace("Посещаемость — 79%, выполнено работ — 11, подготовка — 7 ч.",
                          f"Посещаемость — {att}%, выполнено работ — {hw}, подготовка — {hrs} ч.")
            if "Ваш вывод о посещаемости" in s:
                s = (f"Средняя посещаемость {M['mean_att']:.1f}%, максимум часов {M['max_hours']}, "
                     f"сдали {M['passed']} чел. ({M['pct']:.1f}%). Студентов со строго ниже {th}% — "
                     f"{M['n_low']} (ID: {M['ids']}). Им стоит предложить консультацию: низкая "
                     f"посещаемость связана с риском несдачи экзамена.")
            elif "Два вывода" in s:
                s = (f"1) По гистограмме средняя посещаемость {M['mean_att']:.0f}%. "
                     f"2) Сдали {M['passed']} человек, не сдали {M['n_total']-M['passed']}.")
            elif "Номер группы и средняя посещаемость" in s:
                s = (f"Размеры кластеров: {M['sizes']}. Самая низкая средняя посещаемость у кластера "
                     f"{M['worst']} ({M['worst_mean']:.1f}%).")
            elif "Ваш выбор" in s:
                s = conclusion(M, att, hw, hrs)
            c["source"] = src(s)
        else:
            if s.startswith("# Ваш код. Итоговую"): c["source"] = src(CODE1)
            elif s.strip() == "# Ваш код": c["source"] = src(code2(th))
            elif s.startswith("# Ваши графики"): c["source"] = src(CODE3)
            elif s.startswith("from sklearn.preprocessing"): c["source"] = src(CODE4A)
            elif s.startswith("from sklearn.model_selection"): c["source"] = src(CODE4B)
            elif s.startswith("tree5 = DecisionTreeClassifier"): c["source"] = src(CODE5A)
            elif s.startswith("# Перенесите три числа"): c["source"] = src(code5b(att,hw,hrs,M['best']))
    folder = f"{num}_{SURNAME}"; os.makedirs(folder, exist_ok=True)
    p = os.path.join(folder, f"Практика_{num}.ipynb")
    with open(p, "w", encoding="utf-8") as f: json.dump(nb, f, ensure_ascii=False, indent=1)
    shutil.copy(csv, os.path.join(folder, "data.csv"))
    subprocess.run([sys.executable,"-m","nbconvert","--to","notebook","--execute","--inplace",p], check=True)
    print(f"Готово: {folder}  best={M['best']} acc={M['bacc']:.2f} прогноз={M['res']}")
print("Все билеты готовы.")