import random

class MarkovChain:
    def __init__(self):
        self.model = {}

    def train(self, text):
        words = text.lower().split()

        for i in range(len(words) - 2):
            key = (words[i], words[i + 1])
            next_word = words[i + 2]

            if key not in self.model:
                self.model[key] = []

            self.model[key].append(next_word)

    def generate(self, length=50):
        key = random.choice(list(self.model.keys()))
        result = [key[0], key[1]]

        for _ in range(length - 2):
            if key in self.model:
                next_word = random.choice(self.model[key])
                result.append(next_word)
                key = (key[1], next_word)
            else:
                break

        return " ".join(result)


if __name__ == "__main__":
    with open("sample_text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    mc = MarkovChain()
    mc.train(text)

    print("\nGenerated Text:\n")
    print(mc.generate(50))