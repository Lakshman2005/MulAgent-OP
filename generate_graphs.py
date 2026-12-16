import matplotlib.pyplot as plt
import numpy as np
import os

# Set style
plt.style.use('seaborn-v0_8-muted')
plt.rcParams.update({'font.size': 12, 'font.family': 'serif'})

# Data from Table 1: Execution Time for Major Operations
operations = ['Traffic State Sensing', 'MARL Decision Making', 'Signal Control Execution', 'Reward Evaluation']
times = [3, 6.5, 1.5, 1.5] # Midpoints of ranges (2-4, 5-8, 1-2, 1-2)

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(operations, times, color=['#4285F4', '#EA4335', '#FBBC05', '#34A853'])
ax.set_ylabel('Execution Time (ms)')
ax.set_title('Execution Time Distribution of MARL Operations')
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig('execution_time_graph.png', dpi=300)
plt.close()

# Data from Table 2: Comparative Analysis (Simplified for visualization)
methods = ['Fixed-Time', 'Adaptive', 'Single-Agent', 'Proposed MARL']
waiting_times = [5, 3, 2, 1]
congestion_levels = [5, 3, 2, 1]

x = np.arange(len(methods))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))
rects1 = ax.bar(x - width/2, waiting_times, width, label='Waiting Time Index', color='#4285F4')
rects2 = ax.bar(x + width/2, congestion_levels, width, label='Congestion Level Index', color='#34A853')

ax.set_ylabel('Performance Index (Lower is Better)')
ax.set_title('Comparative Performance Analysis of TSC Methods')
ax.set_xticks(x)
ax.set_xticklabels(methods)
ax.legend()
plt.tight_layout()
plt.savefig('performance_comparison_graph.png', dpi=300)
plt.close()

print("Graphs generated successfully in CWD.")
