import matplotlib.pyplot as plt

plt.switch_backend('Agg')  # 🔥 MUHIM (server mode)

def create_chart(labels, values, filename="chart.png"):
    plt.figure(figsize=(6,6))
    plt.pie(values, labels=labels, autopct='%1.1f%%')
    plt.title("Xarajatlar")
    plt.savefig(filename)
    plt.close()