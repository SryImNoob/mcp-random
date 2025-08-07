from fastmcp import FastMCP

import random

mcp = FastMCP("random")

@mcp.tool()
def randint(a: int, b: int) -> int:
    """
    生成一个[a, b]之间的随机整数
    
    Args:
        a (int): 随机整数的下界
        b (int): 随机整数的上界
    
    Returns:
        int: 生成的随机整数
    """
    return random.randint(a, b)

@mcp.tool()
def uniform(a: float, b: float) -> float:
    """
    生成一个[a, b]之间的随机浮点数
    
    Args:
        a (float): 随机浮点数的下界
        b (float): 随机浮点数的上界
    
    Returns:
        float: 生成的随机浮点数
    """
    return random.uniform(a, b)

@mcp.tool()
def randbytes(n: int) -> bytes:
    return random.randbytes(n)

@mcp.tool()
def choice(items: list) -> any:
    return random.choice(items)

@mcp.tool()
def sample(items: list, k: int) -> list:
    return random.sample(items, k)

@mcp.tool()
def shuffle(items: list) -> None:
    random.shuffle(items)

@mcp.tool()
def choices(items: list, k: int) -> list:
    return random.choices(items, k=k)

if __name__ == "main" :
    mcp.run()
