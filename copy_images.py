import shutil
import os

files_to_copy = {
    r"C:\Users\LAKSHMAN\.gemini\antigravity\brain\06abc61a-5993-4269-83e0-d94c3c9ee6fd\execution_time_graph.png": r"C:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\MulAgent-OP\execution_time_graph.png",
    r"C:\Users\LAKSHMAN\.gemini\antigravity\brain\06abc61a-5993-4269-83e0-d94c3c9ee6fd\performance_comparison_graph.png": r"C:\Users\LAKSHMAN\Downloads\LMA\LMA Pro\MulAgent-OP\performance_comparison_graph.png"
}

for src, dst in files_to_copy.items():
    try:
        shutil.copy2(src, dst)
        print(f"Successfully copied {src} to {dst}")
    except Exception as e:
        print(f"Failed to copy {src}: {e}")
