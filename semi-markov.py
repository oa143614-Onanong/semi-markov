import random
import numpy as np
from collections import defaultdict, Counter

# Example data
weather_sequence = [
    ("Hot", 3),
    ("Cool", 5),
    ("Hot", 2),
    ("Cool", 4),
    ("Hot", 6),
    ("Cool", 3)
]

# Step 1: Extract states and durations
states = [s for s, _ in weather_sequence]
durations = [d for _, d in weather_sequence]
unique_states = list(set(states))
print(states)
# Step 2: Transition counts & sojourn times
transition_counts = defaultdict(Counter)
sojourn_times = defaultdict(list)


for i in range(len(states) - 1):
    current_state = states[i]
    next_state = states[i + 1]
    transition_counts[current_state][next_state] += 1
    sojourn_times[current_state].append(durations[i])
print("transition_counts:   ",transition_counts)
print("sojourn_times:   ",sojourn_times)
# Step 3: Transition probabilities
transition_probs = {
    state: {s: c / sum(counter.values()) for s, c in counter.items()}
    for state, counter in transition_counts.items()
}

print("transition_probs      ",transition_probs)

# Step 4: Average sojourn times
sojourn_means = {state: np.mean(times) for state, times in sojourn_times.items()}

print("sojourn_means         ",sojourn_means)

# --- Simulation ---
def choose_next_state(current_state):
    print(transition_probs[current_state])
    next_states = list(transition_probs[current_state].keys())
    print("next_states    ",next_states)
    probs = list(transition_probs[current_state].values())
    return random.choices(next_states, weights=probs, k=1)[0]

def simulate_weather(start_state, total_hours):
    current_state = start_state
    timeline = []
    hours_elapsed = 0

    while hours_elapsed < total_hours:
        # Sample duration from a normal distribution around the mean
        duration = max(1, round(random.gauss(sojourn_means[current_state], 0.5)))
        for _ in range(duration):
            if hours_elapsed >= total_hours:
                break
            timeline.append(current_state)
            hours_elapsed += 1
        current_state = choose_next_state(current_state)
    return timeline

# --- Results ---
print("Transition Probabilities:", transition_probs)
print("Average Sojourn Times:", sojourn_means)

# Simulate 24 hours starting from Hot
simulated = simulate_weather("Hot", 24)
print("Simulated sequence:", simulated)
