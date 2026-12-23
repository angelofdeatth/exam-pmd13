# %% [markdown]
# # Практический билет № 16 · Проектирование интерфейсов

# %% [markdown]
# **ФИО, группа:** впишите свои данные

# %% [markdown]
# student_id — номер студента, attendance — посещаемость в процентах, homework — число выполненных работ из 20, study_hours — часы подготовки за неделю, passed — результат экзамена (1 — сдал, 0 — не сдал).
# 
# Поместите CSV рядом с блокнотом. В Colab загрузите data.csv через панель «Файлы». Запускайте ячейки сверху вниз. В заданиях 1–3 напишите код самостоятельно. В 4–5 замените все пропуски ____ и допишите выводы. Сохраните блокнот с результатами.

# %%
import pandas as pd
import matplotlib.pyplot as plt
file = 'data.csv'

# %% [markdown]
# ## 1. Подготовка данных · 20 баллов
# Загрузите data.csv в таблицу df. Выведите первые пять строк, типы столбцов, число пропусков по столбцам и число полных повторов. Удалите повторы. Заполните пропуски homework средним по этому столбцу после удаления повторов. Проверьте результат.

# %%
# Ваш код. Итоговую таблицу назовите df.

# %% [markdown]
# ## 2. Анализ данных · 10 баллов
# Найдите среднюю посещаемость, максимум часов подготовки, число и процент сдавших. Выведите ID всех, у кого посещаемость строго ниже 50%, и их количество. Объясните, почему этим студентам стоит предложить консультацию.

# %%
# Ваш код

# %% [markdown]
# **Ваш вывод о посещаемости:** …

# %% [markdown]
# ## 3. Визуализация · 10 баллов
# Постройте гистограмму посещаемости и столбчатую диаграмму числа сдавших и не сдавших. Добавьте названия, подписи осей и понятные метки классов. Запишите по одному выводу с числом для каждого графика.

# %%
# Ваши графики

# %% [markdown]
# **Два вывода:** …

# %% [markdown]
# ## 4. Кластеризация и классификация · 10 баллов
# Дополните шаблон K-Means. По посещаемости и часам подготовки выделите 3 кластера. Покажите размеры групп и среднюю посещаемость. Укажите группу с самой низкой средней посещаемостью. Обучите дерево решений глубины 3 для прогноза passed.

# %%
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
# Впишите названия двух столбцов и число групп.
group_data = df[['____', '____']].copy()
scaled = StandardScaler().fit_transform(group_data)
km = KMeans(n_clusters=____, n_init=10, random_state=42)
group_data['cluster'] = km.fit_predict(scaled)
# Впишите метод подсчёта частот значений.
print(group_data['cluster'].____())
summary = group_data.groupby('cluster')['attendance'].mean()
print(summary)

# %% [markdown]
# **Номер группы и средняя посещаемость:** …

# %%
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Для прогноза заново читаем исходный файл. Среднее считаем только на обучении.
source = pd.read_csv(file).drop_duplicates()
features = ['attendance', 'homework', 'study_hours']
X = source[features]
y = source['____']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42)
imputer = SimpleImputer(strategy='mean')
scaler = StandardScaler()
train = scaler.fit_transform(imputer.fit_transform(X_train))
test = scaler.transform(imputer.transform(X_test))
tree3 = DecisionTreeClassifier(max_depth=____, random_state=42)
tree3.____(train, y_train)

# %% [markdown]
# ## 5. Прогнозирование · 10 баллов
# Сравните Accuracy деревьев глубины 3 и 5 и логистической регрессии. Выберите лучший вариант, при равенстве допустим любой из лидеров. Дайте прогноз для нового студента по данным ниже. Расшифруйте прогноз, проверьте ориентир Accuracy ≥ 0,75 и дайте рекомендацию.
# Посещаемость — 72%, выполнено работ — 13, подготовка — 14 ч.

# %%
tree5 = DecisionTreeClassifier(max_depth=____, random_state=42)
tree5.____(train, y_train)
lr = LogisticRegression(max_iter=1000)
lr.fit(train, y_train)
models = {'tree3': tree3, 'tree5': tree5, 'lr': lr}
scores = {}
for name, model in models.items():
    prediction = model.____(test)
    scores[name] = accuracy_score(y_test, ____)
    print(name, scores[name])

# %%
# Перенесите три числа из билета в порядке attendance, homework, study_hours.
student = pd.DataFrame([[____, ____, ____]], columns=features)
prepared = scaler.transform(imputer.transform(student))
# Введите ключ лучшей модели из словаря models.
best = models['____']
result = best.____(prepared)[0]
print('Прогноз', result)

# %% [markdown]
# **Ваш выбор, смысл прогноза, достижение ориентира и рекомендация преподавателю:** …
