import signal_plot_ops

# Cesta k souboru
file_path = "ekg_signal.txt"

# Volání funkcí z importovaného modulu
print("--- Spouštím externí skript use_signal_plot_ops.py ---")
signal_data = signal_plot_ops.load_signal_from_txt(file_path)

if signal_data:
    avg_val = signal_plot_ops.signal_avg(signal_data)
    print(f"Průměrná hodnota signálu je: {avg_val:.4f}")

    # Vykreslení grafu
    signal_plot_ops.plot_signal(signal_data)
