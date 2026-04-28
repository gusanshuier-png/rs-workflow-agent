from fastapi import FastAPI
# 从 fastapi 库中导入 FastAPI 类。
# 这个类用来创建一个 Web 后端应用。
from pydantic import BaseModel
# 从 pydantic 库中导入 BaseModel。
# 它常用来定义请求数据结构，并自动完成数据校验。

app = FastAPI(title="Remote Sensing Workflow Agent")
# 创建 FastAPI 应用实例。
# app 可以理解成“整个后端服务对象”。
# title 会显示在自动生成的接口文档页面中。

@app.get("/")
# 注册一个 GET 接口，路径是 "/"。
# 当有人访问根路径时，FastAPI 会调用下面这个函数。
def heatlth_check():
    # 这是一个健康检查接口。
    # 常用于确认服务是否已经正常启动。
    return {
        "status": "ok",
        # status 表示当前服务状态正常。
        "message": "Remote Sensing Workflow Agent is running",
        # message 用来提示调用方：当前服务正在运行。
    }

class WorkflowRequest(BaseModel):
    # 这是一个请求体模型。
    # 它规定调用相关接口时，前端传来的 JSON 应该包含哪些字段。
    user_intent: str
    # user_intent 字段的类型是 str，也就是字符串。
    # 它表示“用户的意图”或“用户希望系统完成的任务”。

@app.post("/api/workflow/preview")
# 注册一个 POST 接口，路径是 "/api/workflow/preview"。
# POST 通常表示前端要把数据提交给后端处理。
def preview_workflow(request: WorkflowRequest):
    # request 会自动接收前端传来的 JSON 请求体，
    # 并按照 WorkflowRequest 这个模型进行解析和校验。
    # 如果缺少 user_intent，或者类型不是字符串，
    # FastAPI 会自动返回参数校验错误。
    return {
        "user_intent": request.user_intent,
        # 把用户传进来的 user_intent 原样返回，
        # 方便确认后端已经正确接收到数据。
        "message": "Workflow preview API is not implemented yet. This is a Day 1 placeholder."
        # 这里说明这个接口目前只是占位版本，
        # 真正的工作流预览逻辑还没有实现。
    }
