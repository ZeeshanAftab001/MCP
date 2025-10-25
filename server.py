from fastmcp import FastMCP

mcp=FastMCP("My Server")


@mcp.tool
def add(number1 : int,number2:int)-> int:
    '''adds given two numbers'''
    return number1+number2

if __name__=="__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8000)
