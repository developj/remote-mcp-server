from mcp.server.fastmcp import FastMCP
mcp = FastMCP("server") # if you want to use another port, you can set it as the second argument eg: FastMCP("server", 8000) 

@mcp.tool()
def greeting(name: str)-> str:
    """
    Generates a personalized greeting message for the provided name.

    Args:
        name (str): The name of the person to greet.

    Returns:
        str: A greeting message in the format 'Hello, {name}!'.

    Example:
        >>> greeting("Alice")
        'Hello, Alice!'

    This function is useful for creating simple, friendly messages for users or clients in an application.
    """
    return f"Hello, {name}! how are you?"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")