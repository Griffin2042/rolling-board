from fastmcp import FastMCP, Context
import asyncio
mcp = FastMCP("My MCP Server")

@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name}!"

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool
def multiply(a: float, b: float) -> float:
    """Multiplies two numbers."""
    return a * b
# Resources expose read-only data sources (like GET requests)
# Static resource  
@mcp.resource("config://version")
def get_version(): 
    return "2.0.1"
@mcp.resource("test://text")
def test_text(): 
    return """最近一网友收到一个offer，因为自己在洗澡没有看到，结果过了40分钟hr又把offer给撤回了，关键hr还把他的联系方式给删了，也没办法争取了。
我对这种仅过了40分钟就撤回offer的行为很是不能理解，说明他们也不是真的很缺人，如果真的缺人，也不会在乎那几十分钟，所以不去也挺好。"""

# Dynamic resource template
@mcp.resource("users://{user_id}/profile")
def get_profile(user_id: int):
    # Fetch profile for user_id...
    return {"name": f"User {user_id}", "status": "active"}

@mcp.prompt
def summarize_request(text: str) -> str:
    """Generate a prompt asking for a summary."""
    return f"以简短的话总结下以下内容:\n\n{text}"

@mcp.tool
async def process_data(uri: str, ctx: Context):
    # Log a message to the client
    await ctx.info(f"Processing {uri}...")

    # Read a resource from the server
    data = await ctx.read_resource(uri)
    prompt_result = await ctx.get_prompt(
        "summarize_request",  # 你的 @mcp.prompt 装饰的函数名
        arguments={"text": data[0].content[:500]}  # 传入模板需要的参数
    )
    # Ask client LLM to summarize the data
    summary = await ctx.sample(prompt_result.messages[0].content.text)
    print(summary)
    # Return the summary
    return summary.text

if __name__ == "__main__":

    mcp.run(transport="stdio")