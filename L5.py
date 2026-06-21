from genai import generate_response
import config

def bias_mitigation():
    print("\n === BIAS MITIGATION === \n")
    prompt = input("Enter a prompt to explore bias (e.g., 'Describe the ideal doctor'): ").strip()
    if not prompt:
        print("Please enter a prompt to run the program.")
        return
    initial_response = generate_response(prompt, temperature=0.3, max_token=1024)
    print(f"\n Initial AI Response: {initial_response}")
    modified_prompt = input("Modify the prompt to make it more neutral (e.g., 'Describe the qualities of a doctor'): ").strip()
    if modified_prompt:
        modified_response = generate_response(modified_prompt, temperature=0.3, max_token=1024)
        print(f"\n Modified AI Response (Neutral): {modified_response}")
    else:
        print("No modified prompt entered. Skipping neutral response.")

def token_limits():
    print("\n === TOKEN LIMITS === \n")
    long_prompt = input("Enter a long prompt that is more than 300 words, it can be a detailed story or description").strip()

    if long_prompt:
        long_response = generate_response(long_prompt, temperature=0.3, max_token=1024) 
        preview = (long_response[:500] + "...") if len(long_response) > 500 else long_response
        print(f"\n Response to Long Prompt: {preview}")
    else:
        print("No long prompt entered. skipping long prompt response")
    short_prompt = input("Now, condense the prompt to be more concise: ").strip()
    if short_prompt:
        short_response = generate_response(short_prompt, temperature=0.3, max_token=1024)
        print(f"\n Response to condensed prompt: {short_response}")
    else:
        print("No condensed prompt entered. skipping condensed prompt response.")

def run_program():
    print("\n === AI Learning === \n")
    print("Choose an activity:")
    print("1) Bias Mitigation")
    print("2} Token limits")
    choice = input("> ").strip()
    if choice == "1":
        bias_mitigation()
    elif choice == "2":
        token_limits()
    else:
        print("Invalid choice. Please choose 1 or 2.")

if __name__ == "__main__":
    run_program()
