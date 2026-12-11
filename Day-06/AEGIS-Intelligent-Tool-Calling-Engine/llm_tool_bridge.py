
from google import genai
from google.genai import types

from config import GEMINI_API_KEY, GEMINI_MODEL


class AEGISToolBridge:

    def __init__(self, registry, executor):
        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        self.registry = registry
        self.executor = executor

        self.tools = [
            types.Tool(
                function_declarations=[
                    types.FunctionDeclaration(
                        name="calculator",
                        description=(
                            "Perform addition, subtraction, "
                            "multiplication or division."
                        ),
                        parameters_json_schema={
                            "type": "object",
                            "properties": {
                                "a": {"type": "number"},
                                "b": {"type": "number"},
                                "operation": {
                                    "type": "string",
                                    "enum": [
                                        "add",
                                        "subtract",
                                        "multiply",
                                        "divide"
                                    ]
                                }
                            },
                            "required": [
                                "a",
                                "b",
                                "operation"
                            ]
                        }
                    ),

                    types.FunctionDeclaration(
                        name="weather",
                        description=(
                            "Get the weather information "
                            "currently available from AEGIS."
                        ),
                        parameters_json_schema={
                            "type": "object",
                            "properties": {},
                            "required": []
                        }
                    )
                ]
            )
        ]

    def ask(self, user_request):

        response = self.client.models.generate_content(
            model=GEMINI_MODEL,
            contents=user_request,
            config=types.GenerateContentConfig(
                tools=self.tools,
                automatic_function_calling=(
                    types.AutomaticFunctionCallingConfig(
                        disable=True
                    )
                )
            )
        )

        function_calls = response.function_calls

        # No tool required
        if not function_calls:
            return response.text

        # Execute one tool call at a time
        call = function_calls[0]

        # Check that the requested tool is registered
        if not self.registry.tool_exists(call.name):
            return "AEGIS Security: Unknown tool rejected."

        result = self.executor.execute(
            tool_name=call.name,
            arguments=dict(call.args)
        )

        # Return the execution result to Gemini
        follow_up = self.client.models.generate_content(
            model=GEMINI_MODEL,
            contents=[
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_text(
                            text=user_request
                        )
                    ]
                ),
                response.candidates[0].content,
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_function_response(
                            name=call.name,
                            response=result
                        )
                    ]
                )
            ]
        )

        return follow_up.text
