class Answer:
    def __init__(self, text: str, is_correct: bool, id: int = None):
        self.id = id
        self.text = text
        self.is_correct = is_correct


class Question:
    def __init__(self, position: int, title: str, text: str, image: str = "", id: int = None, possible_answers: list = None):
        self.id = id
        self.position = position
        self.title = title
        self.text = text
        self.image = image
        self.possible_answers = possible_answers or []


def question_from_json(data):
    """JSON -> objet Question. Lève ValueError si le JSON est invalide."""
    if not isinstance(data, dict):
        raise ValueError("Corps JSON manquant ou invalide")

    position = data.get("position")
    if type(position) is not int or position < 1:
        raise ValueError("position doit être un entier supérieur ou égal à 1")

    for field in ("title", "text"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"{field} est obligatoire")

    image = data.get("image", "")
    if not isinstance(image, str):
        raise ValueError("image doit être une chaîne en base 64")

    answers = answers_from_json(data.get("possibleAnswers"))

    return Question(position, data["title"], data["text"], image, possible_answers=answers)


def answers_from_json(data):
    """Liste JSON -> liste d'objets Answer. Lève ValueError si invalide."""
    if not isinstance(data, list) or not data:
        raise ValueError("possibleAnswers doit être une liste non vide")

    answers = []
    for item in data:
        if not isinstance(item, dict):
            raise ValueError("Chaque réponse doit être un objet")
        text = item.get("text")
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Chaque réponse doit avoir un texte")
        if not isinstance(item.get("isCorrect"), bool):
            raise ValueError("isCorrect doit valoir true ou false")
        answers.append(Answer(text, item["isCorrect"]))

    if len({answer.text.strip() for answer in answers}) != len(answers):
        raise ValueError("Deux réponses ne peuvent pas être identiques")
    if sum(answer.is_correct for answer in answers) != 1:
        raise ValueError("Il faut exactement une bonne réponse")

    return answers


def question_to_json(question):
    """Objet Question -> dictionnaire sérialisable en JSON."""
    return {
        "id": question.id,
        "position": question.position,
        "title": question.title,
        "text": question.text,
        "image": question.image,
        "possibleAnswers": [
            {"id": answer.id, "text": answer.text, "isCorrect": answer.is_correct}
            for answer in question.possible_answers
        ],
    }