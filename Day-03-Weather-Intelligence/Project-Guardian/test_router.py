from request_router import RequestRouter

router = RequestRouter()

tests = [
    "What is the weather in Delhi?",
    "Tell me the temperature",
    "Explain artificial intelligence"
]

for message in tests:
    result = router.route(message)
    print(f"Input: {message}")
    print(f"Route: {result}")
    print("-" * 30)