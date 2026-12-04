class Question:
    def __init__(self, position: int, title: str, text: str, image: str = "", id: int = None):
        self.id = id
        self.position = position
        self.title = title
        self.text = text
        self.image = image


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

    return Question(position, data["title"], data["text"], image)


def question_to_json(question):
    """Objet Question -> dictionnaire sérialisable en JSON."""
    return {
        "id": question.id,
        "position": question.position,
        "title": question.title,
        "text": question.text,
        "image": question.image,
    }