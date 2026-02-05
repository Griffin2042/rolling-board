import asyncio
import httpx
from fastmcp import Client
from fastmcp.client.sampling import (
    SamplingMessage,
    SamplingParams,
    RequestContext,
)


async def sampling_handler(
    messages: list[SamplingMessage],
    params: SamplingParams,
    context: RequestContext
) -> str:
    formatted_messages = []
    for msg in messages:
        formatted_messages.append({"role": msg.role, "content": msg.content.text})
    print(formatted_messages)
    api_data = {
        "model": "deepseek-v3-1-250821",  # 你的模型名
        "messages": formatted_messages,
        "max_tokens": 1000,
        
    }
    async with httpx.AsyncClient(timeout=30.0) as http_client:
        try:
            # 注意：这里替换成你模型端口的真实URL
            response = await http_client.post(
                "https://ark.cn-beijing.volces.com/api/v3/chat/completions",  # 例如本地Ollama
                headers={"Authorization": "Bearer b7bbe6a6-c777-4a32-8d2c-649dffb69fe4"},
                json=api_data,
            )
            response.raise_for_status()
            result = response.json()
          
            return result["choices"][0]["message"]["content"]
        except Exception as e:
            return f"[LLM调用失败] {str(e)}"
    

#client = Client("my_server.py", sampling_handler=sampling_handler,)
client = Client("http://127.0.0.1:8000/sse", sampling_handler=sampling_handler,)

async def test_summarization():
    async with client:
        # 调用 process_data，它内部会使用 LLM 进行摘要
        result = await client.call_tool("process_data", {
            "uri": "test://text"
        })
        print(1)
        print(result)
        print(f"LLM 摘要结果: {result.content[0].text}")
#asyncio.run(test_summarization())




async def call_tool(name: str):
    async with client:
        result = await client.call_tool("greet", {"name": name})
        print(result)
        print(result.content[0].type)

#asyncio.run(call_tool("Ford"))

async def main():
    # Connect via stdio to a local script
    async with client:
        tools = await client.list_tools()
        print(f"Available tools: {tools}")
        result = await client.call_tool("add", {"a": 5, "b": 3})
        print(result)
        print(f"Result: {result.content[0].text}")
#asyncio.run(main())


async def get_time():
    # Connect via stdio to a local script
    async with client:
        result = await client.call_tool("get_current_time")
        print(result)
        print(f"Result: {result.content[0].text}")
asyncio.run(get_time())
# # Standard MCP configuration with multiple servers
# config = {
#     "mcpServers": {
#         "weather": {"url": "https://weather-api.example.com/mcp"},
#         "assistant": {"command": "python", "args": ["./assistant_server.py"]}
#     }
# }

# # Create a client that connects to all servers
# client = Client(config)

# async def main():
#     async with client:
#         # Access tools and resources with server prefixes
#         forecast = await client.call_tool("weather_get_forecast", {"city": "London"})
#         answer = await client.call_tool("assistant_answer_question", {"query": "What is MCP?"})