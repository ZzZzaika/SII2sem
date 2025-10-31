import numpy as np
import matplotlib.pyplot as plt

class TriangularFuzzySet: # Представление нечёт. множ. с треуг. функцией принадл.    
    def __init__(self, name, a, b, c):
        self.name = name
        self.a = a
        self.b = b
        self.c = c
    
    def membership(self, x): # Степень принадлежности элемента x к нечёт. множ.
        if self.a <= x <= self.b:
            return (x - self.a) / (self.b - self.a)
        elif self.b < x <= self.c:
            return (self.c - x) / (self.c - self.b)
        elif x < self.a or x > self.c:
            return 0.0

class FuzzyUnion: # Операция объединения нечёт. множ.    
    def __init__(self):
        self.sets = []
    
    def add_set(self, fuzzy_set): # Добавление нечёт. множ.
        self.sets.append(fuzzy_set)
    
    def union(self, x_values): # Вычисление объединения нечёт. множ. для заданных значений
        union_values = []
        for x in x_values:
            membership_values = [f_set.membership(x) for f_set in self.sets]
            union_values.append(max(membership_values))
        return union_values
    
    def evaluate_point(self, x): # Оценка конкрет. точки
        results = {}
        for f_set in self.sets:
            results[f_set.name] = f_set.membership(x)
        results['union'] = max(results.values())
        return results

def create_productivity_sets(): # Нечёткие множества (произв-ть)
    sets = []
    sets.append(TriangularFuzzySet("Низкая", 0, 10, 30))
    sets.append(TriangularFuzzySet("Средняя", 20, 40, 60))
    sets.append(TriangularFuzzySet("Высокая", 50, 65, 80))
    sets.append(TriangularFuzzySet("Отличная", 70, 85, 100))
    return sets

def create_skills_sets(): # (проф. навыки)
    sets = []
    sets.append(TriangularFuzzySet("Начинающий", 0, 15, 40))
    sets.append(TriangularFuzzySet("Средний", 30, 50, 70))
    sets.append(TriangularFuzzySet("Опытный", 60, 75, 90))
    sets.append(TriangularFuzzySet("Эксперт", 80, 90, 100))
    return sets

def plot_evaluation(productivity_value, skills_value): # Визуализация оценки на графике    
    x_range = (0, 100)
    x_values = np.linspace(x_range[0], x_range[1], 1000)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    colors = ['red', 'orange', 'olive', 'green']
    
    productivity_sets = create_productivity_sets() # График произв-ти
    productivity_union = FuzzyUnion()
    
    for i, f_set in enumerate(productivity_sets):
        productivity_union.add_set(f_set)
        y_values = [f_set.membership(x) for x in x_values]
        ax1.plot(x_values, y_values, color=colors[i], alpha=0.7, label=f_set.name, linewidth=2)
    
    perf_membership = productivity_union.union([productivity_value])[0]
    ax1.scatter([productivity_value], [perf_membership], color='black', s=100, zorder=5, marker='o') # Точка оценки произв-ти
    ax1.axvline(x=productivity_value, color='gray', linestyle='--', alpha=0.8, linewidth=1)
    
    ax1.text(productivity_value, perf_membership + 0.05, # Подпись точки
             f'Произв.: {productivity_value}\nСтепень: {perf_membership:.2f}', 
             ha='center', va='bottom', fontsize=10,
             bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.9))
    
    ax1.set_title('Производительность сотрудника', fontsize=14)
    ax1.set_xlabel('Уровень производительности')
    ax1.set_ylabel('Степень принадлежности')
    ax1.legend(loc='upper right')
    ax1.grid(True, alpha=0.2)
    ax1.set_ylim(0, 1.1)
    
    skills_sets = create_skills_sets() # График проф. навыков
    skills_union = FuzzyUnion()
    
    for i, f_set in enumerate(skills_sets):
        skills_union.add_set(f_set)
        y_values = [f_set.membership(x) for x in x_values]
        ax2.plot(x_values, y_values, color=colors[i], alpha=0.7, label=f_set.name, linewidth=2)
    
    skills_membership = skills_union.union([skills_value])[0]
    ax2.scatter([skills_value], [skills_membership], color='black', s=100, zorder=5, marker='o') # Точка оценки навыков
    ax2.axvline(x=skills_value, color='gray', linestyle='--', alpha=0.5, linewidth=1)
    
    ax2.text(skills_value, skills_membership + 0.05, # Подпись точки
             f'Навыки: {skills_value}\nСтепень: {skills_membership:.2f}', 
             ha='center', va='bottom', fontsize=10,
             bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.9))
    
    ax2.set_title('Профессиональные навыки сотрудника', fontsize=14)
    ax2.set_xlabel('Уровень профессиональных навыков')
    ax2.set_ylabel('Степень принадлежности')
    ax2.legend(loc='upper right')
    ax2.grid(True, alpha=0.2)
    ax2.set_ylim(0, 1.1)
    
    plt.tight_layout()
    plt.show()

def evaluate_employee(productivity_value, skills_value): # Оценка сотр-ка на основе произв-ти и навыков
    productivity_sets = create_productivity_sets() # Оценка произв-ти
    productivity_union = FuzzyUnion()
    for p_set in productivity_sets:
        productivity_union.add_set(p_set)
    
    productivity_results = productivity_union.evaluate_point(productivity_value)
    
    skills_sets = create_skills_sets() # Оценка навыков
    skills_union = FuzzyUnion()
    for s_set in skills_sets:
        skills_union.add_set(s_set)
    
    skills_results = skills_union.evaluate_point(skills_value)
    
    print("\nОЦЕНКА СОТРУДНИКА")
    
    print(f"\nПРОИЗВОДИТЕЛЬНОСТЬ ({productivity_value}):")
    max_perf = 0
    max_perf_cat = ""
    for category, value in productivity_results.items():
        if category != 'union':
            print(f"{category}: {value:.3f}")
            if value > max_perf:
                max_perf = value
                max_perf_cat = category
    
    print(f"\nНАВЫКИ ({skills_value}):")
    max_skills = 0
    max_skills_cat = ""
    for category, value in skills_results.items():
        if category != 'union':
            print(f"{category}: {value:.3f}")
            if value > max_skills:
                max_skills = value
                max_skills_cat = category
    
    print(f"\nВЫВОД:")
    print(f"Производительность: {max_perf_cat} (степень: {max_perf:.3f})")
    print(f"Навыки: {max_skills_cat} (степень: {max_skills:.3f})")
    
    plot_evaluation(productivity_value, skills_value) # Визуализация
    
    return {
        'productivity': productivity_results,
        'skills': skills_results
    }

def main():
    print("\nОЦЕНКА КАЧЕСТВА РАБОТЫ СОТРУДНИКОВ")
    
    while True:
        try:
            print("\nВведите оценки сотрудника (0-100):")
            productivity = float(input("Производительность (0-100): "))
            skills = float(input("Профессиональные навыки (0-100): "))
            
            if not (0 <= productivity <= 100) or not (0 <= skills <= 100):
                print("Ошибка: значения должны быть в диапазоне 0-100")
                continue
            
            evaluate_employee(productivity, skills)
            
                
        except ValueError:
            print("Ошибка: введите числа")

if __name__ == "__main__":
    main()