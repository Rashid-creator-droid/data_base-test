class TestNameFormatter:
    def __init__(self, raw_name: str):
        self.raw_name = raw_name

    def get_method_name(self) -> str:
        name = self.raw_name.split("#")[-1]

        if name.startswith("test_"):
            name = name[len("test_"):]

        parts = name.split("_")
        parts = [part.capitalize() for part in parts]

        return " ".join(parts)
