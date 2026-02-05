# time_server.py
import asyncio
from datetime import datetime
from fastmcp import FastMCP, Context
import sys
import platform
from datetime import datetime
from pathlib import Path
# 1. 创建MCP服务器实例
mcp = FastMCP("Time Server")

# 2. 定义工具 - 获取当前时间
@mcp.tool
async def get_current_time(ctx: Context) -> str:
    """获取服务器的当前系统时间（UTC+8）。"""
    # 使用异步方法等待片刻（模拟可能的延迟，非必需）
    # await asyncio.sleep(0.1) 
    
    # 获取当前时间并格式化
    current_time = datetime.now()
    # 格式化为易读的字符串，例如：2024-12-30 10:30:00
    formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")
    
    # 可选：通过Context向客户端发送一条信息日志
    await ctx.info(f"正在查询系统时间...")
    
    return formatted_time

# 4. Server启动入口（重要！）

@mcp.tool
async def get_system_info(ctx: Context) -> dict:
    """
    获取当前运行服务器的系统环境信息。
    
    返回:
        dict: 包含平台、Python版本等信息的字典。
    """
    await ctx.info("正在收集系统信息...")
    info = {
        "platform": platform.platform(),
        "python_version": sys.version,
        "machine": platform.machine(),
    }
    return info  # AI能很好地处理返回的字典

@mcp.tool
async def get_file_stats(ctx: Context, file_path: str) -> dict:
    """
    获取指定文件的详细统计信息。
    
    参数:
        file_path (str): 需要查询的文件的完整路径。
        
    返回:
        dict: 包含文件状态、大小、时间等详细信息的字典。如果出错，返回包含错误信息的字典。
    """
    result = {
        "success": False,
        "file_path": file_path,
        "error": None,
        "stats": {}
    }
    
    try:
        path = Path(file_path)
        
        # 基础检查
        if not path.exists():
            result["error"] = "文件或路径不存在。"
            return result
        if not path.is_file():
            result["error"] = "路径指向的不是一个文件。"
            return result
        
        # 获取详细的stat信息
        stat_info = path.stat()
        
        # 核心信息
        result["stats"].update({
            "name": path.name,
            "directory": str(path.parent),
            "size_bytes": stat_info.st_size,
            "size_human": f"{stat_info.st_size:,} 字节",  # 格式化数字
            "created_at": datetime.fromtimestamp(stat_info.st_ctime).isoformat(),
            "modified_at": datetime.fromtimestamp(stat_info.st_mtime).isoformat(),
            "accessed_at": datetime.fromtimestamp(stat_info.st_atime).isoformat(),
        })
        
        # 计算可读的文件大小
        size = stat_info.st_size
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0 or unit == 'GB':
                result["stats"]["size_formatted"] = f"{size:.2f} {unit}"
                break
            size /= 1024.0
        
        # 权限信息（Unix和Windows兼容）
        if platform.system() != "Windows":
            import stat
            mode = stat_info.st_mode
            result["stats"]["permissions"] = {
                "octal": oct(mode & 0o777),
                "user_readable": bool(mode & stat.S_IRUSR),
                "user_writable": bool(mode & stat.S_IWUSR),
                "user_executable": bool(mode & stat.S_IXUSR),
            }
        
        result["success"] = True
        await ctx.info(f"已成功获取文件统计: {path.name}")
        
    except PermissionError:
        result["error"] = "权限不足，无法访问此文件。"
    except OSError as e:
        result["error"] = f"系统错误: {str(e)}"
    except Exception as e:
        result["error"] = f"未知错误: {str(e)}"
    
    return result
if __name__ == "__main__":
    mcp.run(transport="stdio")