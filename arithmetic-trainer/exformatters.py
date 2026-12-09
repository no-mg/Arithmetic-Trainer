# краткая инфа о заданиях
class SimpleExportFormatter:
    def format(self, results):
        data = []
        for result in results:
            data.append({"question": result.task.question, "correct": result.correct})
        return data


# подробная инфа о заданиях
class FullExportFormatter:
    def format(self, results):
        data = []
        for result in results:
            data.append(
                {
                    "question": result.task.question,
                    "correct_answer": result.task.answer,
                    "user_answer": result.user_answer,
                    "correct": result.correct,
                }
            )
        return data
