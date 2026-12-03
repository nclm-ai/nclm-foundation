from nclm.vision.recognizer import ShapeRecognizer
from nclm.memory.store import save_observation, read_memory

nclm = ShapeRecognizer()

print("NCLM Foundation v0.2")
print("Recognition + Memory")
print("------------------------")

while True:
    shape = input("What shape do you see? (or type exit): ")

    if shape.lower().strip() == "exit":
        break

    result = nclm.recognize(shape)

    if result["recognized"]:
        print("NCLM recognized:", result["label"])
        save_observation(result["label"])
    else:
        print("NCLM is not sure about that shape.")

print("\nNCLM remembered:")

for record in read_memory():
    print("-", record["label"], record["timestamp"])
