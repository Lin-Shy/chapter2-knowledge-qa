from __future__ import annotations

import sys
import os
import json
import time
import uuid
from contextlib import redirect_stdout, contextmanager
from pathlib import Path
from typing import Annotated, Any, Dict, Literal

from mcp.server.fastmcp import FastMCP
from pydantic import Field, BaseModel, ConfigDict

from chapter2_knowledge_qa.mcp.retrieval_service import get_service


PROJECT_ROOT = Path(__file__).resolve().parents[3]

PathText = Annotated[str, Field(min_length=1, max_length=4096)]
RequestText = Annotated[str, Field(min_length=1, max_length=32768)]
QueryText = Annotated[str, Field(max_length=32768)]
IdentifierText = Annotated[str, Field(min_length=1, max_length=512)]
ResultIdText = Annotated[str, Field(min_length=1, max_length=128)]
TopK = Annotated[int, Field(ge=1, le=20)]
LineLimit = Annotated[int, Field(ge=1, le=1000)]
IterationLimit = Annotated[int, Field(ge=1, le=10)]
TimeoutSeconds = Annotated[int, Field(ge=1, le=86400)]
DetailLevel = Literal["candidates", "detail", "content", "full", "legacy", "all"]
NavigationBudget = Annotated[int, Field(ge=1000, le=24000)]
SourceLine = Annotated[int, Field(ge=1)]


def _bool_env(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.lower() in {"1", "true", "yes", "on"}













mcp = FastMCP(
    "principia-blastfoam",
    instructions=(
        "Chapter 2 knowledge retrieval only. No simulation or domain execution tools are loaded."
    ),
)


@contextmanager
def _tool_observation(name: str):
    """Record names and timings on stderr, never query text or credentials."""
    start=time.monotonic();status='ok'
    print(json.dumps({'event':'principia_tool_start','tool':name}),file=sys.stderr,flush=True)
    try:yield
    except Exception:
        status='error';raise
    finally:
        print(json.dumps({'event':'principia_tool_end','tool':name,'status':status,
                          'seconds':round(time.monotonic()-start,6)}),file=sys.stderr,flush=True)


def _call_service(method_name: str, *args: Any, **kwargs: Any) -> Dict[str, Any]:
    # stdio MCP uses stdout for JSON-RPC. Keep legacy retriever print output on stderr.
    with redirect_stdout(sys.stderr), _tool_observation(method_name):
        method = getattr(get_service(), method_name)
        return method(*args, **kwargs)




@mcp.tool()
def get_status() -> Dict[str, Any]:
    """Return server status and loaded knowledge graph statistics."""
    return _call_service("get_status")


@mcp.tool()
def locate_case_edits(query: RequestText, tutorial_case: PathText, translation: QueryText = "", budget: NavigationBudget = 5000, original_request: QueryText = "") -> str:
    """定位算例要修改的完整字典路径、原文及有来源的关联配置。自然语言需求可附忠实英文翻译；关系不保证物理适用。"""
    from chapter2_knowledge_qa.mcp import knowledge_navigation as navigation
    with redirect_stdout(sys.stderr), _tool_observation('locate_case_edits'):
        from chapter2_knowledge_qa.mcp.request_context import locate_with_context
        return json.dumps(locate_with_context(navigation.locate,query,tutorial_case,translation,budget,original_request),ensure_ascii=False,separators=(',',':'))


@mcp.tool()
def check_case_dependencies(case_path: PathText, tutorial_case: PathText, budget: NavigationBudget = 5000) -> str:
    """检查编辑后实际算例的条件依赖。仅审核范围内全零常数黏度可排除黏性依赖；unknown 不等于适用或通过，不替代运行检查。"""
    from chapter2_knowledge_qa.mcp import knowledge_navigation as navigation
    with redirect_stdout(sys.stderr), _tool_observation('check_case_dependencies'):
        return json.dumps(navigation.assess(_validated_case_path(case_path),tutorial_case,budget),ensure_ascii=False,separators=(',',':'))


@mcp.tool()
def read_knowledge_source(path: PathText, start: SourceLine = 1, end: SourceLine = 80, budget: NavigationBudget = 5000) -> str:
    """读取定位器返回的语料路径及行号，保留来源散列。complete=false 表示只读到该范围的前缀，可缩小范围继续读取。"""
    from chapter2_knowledge_qa.mcp import knowledge_navigation as navigation
    with redirect_stdout(sys.stderr), _tool_observation('read_knowledge_source'):
        return json.dumps(navigation.source(path,start,end,budget),ensure_ascii=False,separators=(',',':'))


@mcp.tool()
def get_case_by_intent(query: RequestText) -> Dict[str, Any]:
    """Resolve a user query or alias such as DDT to a known blastFoam tutorial case."""
    return _call_service("get_case_by_intent", query)


@mcp.tool()
def get_files_for_case(case_path: PathText, original_request: QueryText = "") -> Dict[str, Any]:
    """Return the full tutorial file inventory; optional task context adds read-only navigation."""
    result = _call_service("get_files_for_case", case_path)
    if not original_request:return result
    from chapter2_knowledge_qa.mcp import knowledge_navigation as navigation
    from chapter2_knowledge_qa.mcp.file_navigation import attach_file_navigation
    with redirect_stdout(sys.stderr):
        return attach_file_navigation(result,original_request,navigation)


@mcp.tool()
def find_variable(case_path: PathText, variable_name: IdentifierText) -> Dict[str, Any]:
    """Find files in a case that define a variable by exact variable name."""
    return _call_service("find_variable", case_path, variable_name)


@mcp.tool()
def get_file_content(
    case_path: PathText,
    file_path: PathText,
    max_lines: LineLimit = 120,
) -> Dict[str, Any]:
    """Read tutorial file content from BLASTFOAM_TUTORIALS."""
    return _call_service("get_file_content", case_path, file_path, max_lines=max_lines)


@mcp.tool()
def get_modification_targets(
    user_request: RequestText,
    case_path: PathText | None = None,
    top_k: TopK = 5,
) -> Dict[str, Any]:
    """Return likely case files that should be modified for a user request."""
    return _call_service("get_modification_targets", user_request, case_path=case_path, top_k=top_k)


@mcp.tool()
def search_case_content(
    query: QueryText = "",
    case_path: PathText | None = None,
    file_path: PathText | None = None,
    variable_name: IdentifierText | None = None,
    top_k: TopK = 5,
    include_file_content: bool = False,
    max_iterations: IterationLimit = 1,
    detail_level: DetailLevel = "candidates",
    result_id: ResultIdText | None = None,
    max_detail_lines: LineLimit = 120,
) -> Dict[str, Any]:
    """Search case content in two stages. Defaults to candidates; use detail_level='detail' with result_id for content."""
    return _call_service(
        "search_case_content",
        query,
        case_path=case_path,
        file_path=file_path,
        variable_name=variable_name,
        top_k=top_k,
        include_file_content=include_file_content,
        max_iterations=max_iterations,
        detail_level=detail_level,
        result_id=result_id,
        max_detail_lines=max_detail_lines,
    )


@mcp.tool()
def search_user_guide(
    query: QueryText = "",
    top_k: TopK = 5,
    detail_level: DetailLevel = "candidates",
    result_id: ResultIdText | None = None,
) -> Dict[str, Any]:
    """Search the BlastFoam user guide in two stages. Defaults to candidates; use detail_level='detail' with result_id for content."""
    return _call_service(
        "search_user_guide",
        query,
        top_k=top_k,
        detail_level=detail_level,
        result_id=result_id,
    )
























_untraced_call_tool = mcp.call_tool


async def _traced_call_tool(name: str, arguments: dict[str, Any]):
    """Optional experiment trace; disabled unless the caller configures a directory."""
    directory=os.getenv('PRINCIPIA_TOOL_TRACE_DIR','')
    if not directory:return await _untraced_call_tool(name,arguments)
    root=Path(directory);root.mkdir(parents=True,exist_ok=True)
    path=root/(str(uuid.uuid4())+'.json');start=time.monotonic()
    record={'tool':name,'arguments':arguments,'started_at':time.time(),'status':'running'}
    def write():
        temp=path.with_suffix('.tmp')
        temp.write_text(json.dumps(record,ensure_ascii=False,indent=2,default=lambda x:x.model_dump(mode='json') if hasattr(x,'model_dump') else str(x)))
        temp.replace(path)
    write()
    try:
        result=await _untraced_call_tool(name,arguments)
        record.update(status='ok',result=result)
        return result
    except BaseException as error:
        record.update(status='error',error_type=type(error).__name__)
        raise
    finally:
        record['seconds']=time.monotonic()-start;write()


mcp.call_tool = _traced_call_tool
mcp._mcp_server.call_tool(validate_input=False)(_traced_call_tool)


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
