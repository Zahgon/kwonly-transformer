from typing import Dict

import libcst as cst
from libcst import SimpleWhitespace

# TODO: `functions` dictionary should use <module.function> as name.


class FunctionParametersTransformer(cst.CSTTransformer):
    def __init__(self, threshold: int = 2) -> None:
        self.functions: Dict[str, cst.Parameters] = {}
        self.threshold = threshold

    def leave_FunctionDef(
        self, original_node: cst.FunctionDef, updated_node: cst.FunctionDef
    ) -> cst.FunctionDef:
        pass


class CallArgumentsTransformer(cst.CSTTransformer):
    def __init__(self, functions: Dict[str, cst.Parameters]) -> None:
        self.functions = functions

    def leave_Call(self, original_node: cst.Call, updated_node: cst.Call) -> cst.Call:
        pass
