class ToolRegistry:

    def __init__(self):
        self.tools = {}

    def register_tool(self,name,description,function):
        if name in self.tools:
            raise ValueError(f"Tool already registered: {name}")

        self.tools[name] =  {
            "description": description,
            "function": function
        }

    def get_tool(self,name):
        return self.tools.get(name)

    def list_tools(self):
        return list(self.tools.keys())

    def tool_exists(self,name):
        return name in self.tools