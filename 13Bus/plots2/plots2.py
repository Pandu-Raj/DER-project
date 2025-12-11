import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Base voltage for 4.16 kV level (line-to-neutral)
base_voltage = 2400  # 4.16 kV / sqrt(3)

# Data loading (assuming files are saved locally)
nodes = ['634', '671', '675']
volt_with_ev = {}
volt_no_ev = {}
ev_agg = {}

# Load your provided data directly into DataFrames
volt_with_ev['634'] = pd.read_csv('IEEE13Nodeckt_Mon_volt_634_1.csv', 
    names=['hour', 't(sec)', 'V1', 'VAngle1', 'V2', 'VAngle2', 'V3', 'VAngle3', 'I1', 'IAngle1', 'I2', 'IAngle2', 'I3', 'IAngle3'], header=0)
volt_no_ev['634'] = pd.read_csv('IEEE13Nodeckt_Mon_volt_634_no_ev_1.csv', 
    names=['hour', 't(sec)', 'V1', 'VAngle1', 'V2', 'VAngle2', 'V3', 'VAngle3', 'I1', 'IAngle1', 'I2', 'IAngle2', 'I3', 'IAngle3'], header=0)
ev_agg['634'] = pd.read_csv('IEEE13Nodeckt_Mon_ev_634_a_1.csv', 
    names=['hour', 't(sec)', 'P1 (kW)', 'Q1 (kvar)', 'P2 (kW)', 'Q2 (kvar)'], header=0)

volt_with_ev['671'] = pd.read_csv('IEEE13Nodeckt_Mon_volt_671_1.csv', 
    names=['hour', 't(sec)', 'V1', 'VAngle1', 'V2', 'VAngle2', 'V3', 'VAngle3', 'I1', 'IAngle1', 'I2', 'IAngle2', 'I3', 'IAngle3'], header=0)
volt_no_ev['671'] = pd.read_csv('IEEE13Nodeckt_Mon_volt_671_no_ev_1.csv', 
    names=['hour', 't(sec)', 'V1', 'VAngle1', 'V2', 'VAngle2', 'V3', 'VAngle3', 'I1', 'IAngle1', 'I2', 'IAngle2', 'I3', 'IAngle3'], header=0)
ev_agg['671'] = pd.read_csv('IEEE13Nodeckt_Mon_ev_671_a_1.csv', 
    names=['hour', 't(sec)', 'P1 (kW)', 'Q1 (kvar)', 'P2 (kW)', 'Q2 (kvar)'], header=0)

volt_with_ev['675'] = pd.read_csv('IEEE13Nodeckt_Mon_volt_675_1.csv', 
    names=['hour', 't(sec)', 'V1', 'VAngle1', 'V2', 'VAngle2', 'V3', 'VAngle3', 'I1', 'IAngle1', 'I2', 'IAngle2', 'I3', 'IAngle3'], header=0)
volt_no_ev['675'] = pd.read_csv('IEEE13Nodeckt_Mon_volt_675_no_ev_1.csv', 
    names=['hour', 't(sec)', 'V1', 'VAngle1', 'V2', 'VAngle2', 'V3', 'VAngle3', 'I1', 'IAngle1', 'I2', 'IAngle2', 'I3', 'IAngle3'], header=0)
ev_agg['675'] = pd.read_csv('IEEE13Nodeckt_Mon_ev_675_a_1.csv', 
    names=['hour', 't(sec)', 'P1 (kW)', 'Q1 (kvar)', 'P2 (kW)', 'Q2 (kvar)'], header=0)

# Convert voltages to pu and calculate average
for node in nodes:
    for df in [volt_with_ev[node], volt_no_ev[node]]:
        df['V_avg_pu'] = (df['V1'] + df['V2'] + df['V3']) / 3 / base_voltage

# Calculate metrics for stability
metrics = {'with_ev': {}, 'no_ev': {}}
for node in nodes:
    metrics['with_ev'][node] = {
        'mean': volt_with_ev[node]['V_avg_pu'].mean(),
        'min': volt_with_ev[node]['V_avg_pu'].min(),
        'max': volt_with_ev[node]['V_avg_pu'].max()
    }
    metrics['no_ev'][node] = {
        'mean': volt_no_ev[node]['V_avg_pu'].mean(),
        'min': volt_no_ev[node]['V_avg_pu'].min(),
        'max': volt_no_ev[node]['V_avg_pu'].max()
    }

# Figure 1: Bar Plot
mean_with_ev = [metrics['with_ev'][node]['mean'] for node in nodes]
mean_no_ev = [metrics['no_ev'][node]['mean'] for node in nodes]
error_with_ev = [(metrics['with_ev'][node]['max'] - metrics['with_ev'][node]['min']) / 2 for node in nodes]
error_no_ev = [(metrics['no_ev'][node]['max'] - metrics['no_ev'][node]['min']) / 2 for node in nodes]

x = np.arange(len(nodes))
width = 0.35

plt.figure(figsize=(10, 6))
plt.bar(x - width/2, mean_with_ev, width, label='With EVs', color='b', yerr=error_with_ev, capsize=5)
plt.bar(x + width/2, mean_no_ev, width, label='Without EVs', color='r', yerr=error_no_ev, capsize=5)
plt.xlabel('Node')
plt.ylabel('Average Voltage (pu)')
plt.title('Voltage Stability Comparison (Extreme Load)')
plt.xticks(x, nodes)
plt.axhline(1.05, color='gray', linestyle='--', linewidth=0.5, label='1.05 pu')
plt.axhline(0.95, color='gray', linestyle='--', linewidth=0.5, label='0.95 pu')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('bar_plot_voltage_stability.png')
plt.show()

# Figure 2: Time Series Plot
plt.figure(figsize=(15, 10))
for i, node in enumerate(nodes, 1):
    plt.subplot(3, 1, i)
    plt.plot(volt_with_ev[node]['hour'], volt_with_ev[node]['V_avg_pu'], label=f'With EVs (Node {node})', color='b')
    plt.plot(volt_no_ev[node]['hour'], volt_no_ev[node]['V_avg_pu'], label=f'Without EVs (Node {node})', color='r', linestyle='--')
    plt.axhline(1.05, color='gray', linestyle='--', linewidth=0.5)
    plt.axhline(0.95, color='gray', linestyle='--', linewidth=0.5)
    plt.xlabel('Hour')
    plt.ylabel('Voltage (pu)')
    plt.title(f'Voltage Profile at Node {node}')
    plt.legend()
    plt.grid(True)
plt.tight_layout()
plt.savefig('time_series_voltage.png')
plt.show()

# Figure 3: Voltage vs. EV Power Plot
plt.figure(figsize=(15, 10))
for i, node in enumerate(nodes, 1):
    plt.subplot(3, 1, i)
    ax1 = plt.gca()
    ax1.plot(volt_with_ev[node]['hour'], volt_with_ev[node]['V_avg_pu'], label='V_avg (pu)', color='b')
    ax1.set_xlabel('Hour')
    ax1.set_ylabel('Voltage (pu)', color='b')
    ax1.tick_params(axis='y', labelcolor='b')
    ax1.axhline(1.05, color='gray', linestyle='--', linewidth=0.5)
    ax1.axhline(0.95, color='gray', linestyle='--', linewidth=0.5)

    ax2 = ax1.twinx()
    ax2.plot(ev_agg[node]['hour'], ev_agg[node]['P1 (kW)'], label='P1 (kW)', color='r')
    ax2.plot(ev_agg[node]['hour'], ev_agg[node]['Q1 (kvar)'], label='Q1 (kvar)', color='g', linestyle='--')
    ax2.set_ylabel('Power (kW/kvar)', color='r')
    ax2.tick_params(axis='y', labelcolor='r')

    plt.title(f'Voltage vs. EV Power at Node {node}')
    ax1.legend(loc='upper left')
    ax2.legend(loc='upper right')
    plt.grid(True)
plt.tight_layout()
plt.savefig('voltage_vs_ev_power.png')
plt.show()

# Print stability summary
print("Voltage Stability Summary:")
for node in nodes:
    print(f"\nNode {node}:")
    print(f"With EVs - Mean: {metrics['with_ev'][node]['mean']:.4f}, Range: {metrics['with_ev'][node]['min']:.4f}-{metrics['with_ev'][node]['max']:.4f}")
    print(f"No EVs  - Mean: {metrics['no_ev'][node]['mean']:.4f}, Range: {metrics['no_ev'][node]['min']:.4f}-{metrics['no_ev'][node]['max']:.4f}")

    