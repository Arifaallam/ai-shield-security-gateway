from app.security.prompt_detector import PromptInjectionDetector

detector = PromptInjectionDetector()

prompt = input("Enter your prompt: ")

result = detector.detect(prompt)

print(result)