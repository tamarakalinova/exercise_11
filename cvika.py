class StudentsGrades:
    def __init__(self, scores):
        self.scores = scores

    def get_by_index(self, index):
        return self.scores[index]

    def count(self):
        return len(self.scores)

    def get_grade(self, index):
        score = self.scores[index]

        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        elif score >= 50:
            return "E"
        else:
            return "F"


    def find(self, score):
        results = []

        for i in range(len(self.scores)):
            if self.scores[i] == score:
                results.append(i)

        return results


    def get_sorted(self):
        scores = self.scores.copy()
        n = len(scores)

        for i in range(n):
            for j in range(0, n - i - 1):
                if scores[j] > scores[j + 1]:
                    scores[j], scores[j + 1] = scores[j + 1], scores[j]

        return scores


def main():
    results = StudentsGrades([85, 42, 91, 67, 50, 73, 100, 38, 58])

    students_count = results.count()
    print(f"Počet studentů: {students_count}")

    for i in range(students_count):
        print(f"Student {i}: {results.get_by_index(i)} points - {results.get_grade(i)}")

    best_students = results.find(100)
    print(f"Index(y) studentů se 100 body: {best_students}")

    score_sort = results.get_sorted()
    print(f"Vzestupně seřazené výsledky: {score_sort}")


if __name__ == "__main__":
    main()
