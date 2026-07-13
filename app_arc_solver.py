# MEA v10.6.5 — ARC-AGI SOLVER ENGINE
import json, subprocess, sys

def solver_agente(task_json):
    tool_path = "arc_tool.py"
    # O prompt force a IA a tratar o grid como um problema de lógica algorítmica
    ISSUE_STMT = """
    TASK: Solve the ARC-AGI grid problem.
    1. Analyze the 'train' input/output grids to infer the transformation logic.
    2. Write a Python script in 'arc_tool.py' that applies this logic to 'test' input.
    3. The script must output the exact 2D list for the output grid.
    
    <<<<<<< SEARCH
    # EMPTY_ARC_SOLVER
    =======
    import json
    def solve(input_grid):
        # [A IA vai escrever a lógica aqui, por exemplo: preencher buracos, rotacionar, espelhar]
        return input_grid # IA substitui por lógica real
    
    # ... executa a lógica e imprime o output ...
    >>>>>>> REPLACE
    """
    
    # O Kernel MEA gerencia a síntese da lógica
    subprocess.run([sys.executable, "core.py", tool_path, "test", ISSUE_STMT])
    
    # Executa a solução proposta
    res = subprocess.run([sys.executable, tool_path], capture_output=True, text=True)
    return res.stdout