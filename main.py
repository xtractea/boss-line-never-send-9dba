"""The draft that stays in the drafts folder forever."""


class UnsentMessage:
    def __init__(self, opening: str, sting: str) -> None:
        self.opening = opening
        self.sting = sting

    def render(self) -> str:
        return f"{self.opening} — {self.sting}"


message = UnsentMessage(
    "Congrats on presenting my idea at the all-hands",
    "next time, steal the follow-up questions too, because I'm done being your unpaid ghostwriter.",
)

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(message.render() + "\n")
