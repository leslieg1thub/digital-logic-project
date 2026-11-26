# ==========================================
# CAMPUS BITEZ: DIGITAL LOGIC SYSTEM SIMULATION
# ==========================================

# --- MODULE 1: MEMORY / STATE REGISTER (Mock Database) ---
# In digital systems, data and states are stored in registers or memory. 
# Here, a list of dictionaries acts as our system memory.
food_database = []

# --- MODULE 2: INPUT INTERFACE & VALIDATION ---
def post_food_drop():
    print("\n--- [INPUT MODULE] Post Surplus Food ---")
    title = input("Enter food description (e.g., Leftover Pizza): ")
    location = input("Enter pickup building/location: ")
    
    # Input handling for numerical distance (simulating sensor input data)
    try:
        distance_m = int(input("Enter distance from campus center (in meters): "))
    except ValueError:
        print(" Error: Invalid input format. Expected integer value for distance.")
        return
    
    # Create a record representing a state change / stored memory entry
    new_drop = {
        "id": len(food_database) + 1,
        "title": title,
        "location": location,
        "distance": distance_m,
        "status": "AVAILABLE"  # Initial State: Equivalent to an active binary flag
    }
    
    food_database.append(new_drop)
    print(" Success! Food drop data successfully written to system memory.")

# --- MODULE 3: ALGORITHM & CONDITIONAL LOGIC GATES (Outputs) ---
def view_nearby_food():
    print("\n--- [OUTPUT MODULE] Live Feed: Filtered Data ---")
    if not food_database:
        print("System memory is empty. No food drops available.")
        return

    found_items = False
    
    # DIGITAL LOGIC CONCEPT: COMBINATIONAL LOGIC GATES (AND / COMPARISON GATES)
    # The 'if' statement below acts like a multi-input AND gate:
    # Condition A: drop["status"] == "AVAILABLE"
    # Condition B: drop["distance"] <= 500 (Sensor threshold check)
    for drop in food_database:
        is_available = (drop["status"] == "AVAILABLE")
        is_within_range = (drop["distance"] <= 500)
        
        # Simulating an AND gate evaluation
        if is_available and is_within_range:
            found_items = True
            print(f"[ID: {drop['id']}] {drop['title']} @ {drop['location']} ({drop['distance']}m away) [State: ACTIVE]")
            
    if not found_items:
        print("Logic Filter Output: No items match the active 500m threshold criteria.")

# --- MODULE 4: STATE TRANSITION LOGIC (State Machine) ---
def claim_food():
    view_nearby_food()
    if not food_database:
        return
        
    try:
        choice = int(input("\nEnter the ID of the food you want to claim: "))
        for drop in food_database:
            if drop["id"] == choice:
                # DIGITAL LOGIC CONCEPT: STATE TRANSITION
                # Checking current state before executing a transition
                if drop["status"] == "AVAILABLE":
                    # Transition State from "AVAILABLE" to "CLAIMED" (State change event)
                    drop["status"] = "CLAIMED"
                    print(f" State Transition Successful! Item {drop['id']} status changed to: CLAIMED")
                    print(f"Head to {drop['location']} for pickup.")
                    return
                else:
                    print(" State Error: Item is already in 'CLAIMED' or inactive state.")
                    return
        print(" Error: Selected ID does not exist in system memory.")
    except ValueError:
        print("Error: Please enter a valid numerical ID.")

# --- MAIN CONTROLLER LOOP (System Simulation Interface) ---
def main():
    while True:
        print("\n=======================================")
        print("    CAMPUS BITEZ DIGITAL LOGIC SIMULATOR ")
        print("=======================================")
        print("1. Input: Post Surplus Food (Organizer)")
        print("2. Output: View Filtered Feed (Student)")
        print("3. State Transition: Claim Food Item")
        print("4. Exit Simulation")
        
        choice = input("Select system control option (1-4): ")
        
        if choice == '1':
            post_food_drop()
        elif choice == '2':
            view_nearby_food()
        elif choice == '3':
            claim_food()
        elif choice == '4':
            print("Shutting down digital system simulation. Goodbye!")
            break
        else:
            print(" Invalid control signal. Please pick an option between 1 and 4.")

# Program entry point
if __name__ == "__main__":
    main()