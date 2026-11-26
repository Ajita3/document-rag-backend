
from app.services.rag import generate_answer


question = "What is the notice period mentioned in the offer letter?"

result = generate_answer(question)

print("\nQuestion:")
print(question)

print("\nAnswer:")
print(result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(source)
