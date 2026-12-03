class ShapeRecognizer:
    def recognize(self, shape):
        supported_shapes = {
            "circle",
            "square",
            "triangle",
            "rectangle"
        }

        shape = shape.lower().strip()

        if shape in supported_shapes:
            return {
                "recognized": True,
                "label": shape,
                "confidence": 1.0
            }

        return {
            "recognized": False,
            "label": "unknown",
            "confidence": 0.0
        }
