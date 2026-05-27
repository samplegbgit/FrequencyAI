def analyze_frequency(data):
    freqs = [float(row[1]) for row in data]

    avg_freq = sum(freqs) / len(freqs)

    print("\n--- Frequency Analysis ---\n")
    print("Average Frequency:", round(avg_freq, 2), "Hz")

    print("\nAbnormal Frequencies:")
    for i, f in enumerate(freqs):
        if abs(f - avg_freq) > 30:
            print(f"Time {i+1}: {f} Hz")

    highest = max(freqs)
    lowest = min(freqs)

    print("\nHighest Frequency:", highest, "Hz")
    print("Lowest Frequency:", lowest, "Hz")

    if highest > 100:
        print("High-frequency spike detected")