import subprocess
import sys

def run_llm(prompt_path):
    # Run the LLM (phi-3-mini) with llama.cpp's main script; adjust for your path
    llama_cmd = [
        "./llama.cpp/main",  # Path to llama.cpp binary
        "-m", "./llama.cpp/models/phi-3-mini.gguf",
        "-f", prompt_path,
        "-n", "512"
    ]
    print("Running LLM with prompt:", prompt_path)
    result = subprocess.run(llama_cmd, capture_output=True, text=True)
    print("Agent Output:")
    print(result.stdout)
    return result.stdout

def main():
    print("Etherix Agent (Raspberry Pi Local AI)")
    print("Select a task:")
    print("1. Research")
    print("2. Article Writing")
    print("3. Web3 Code Example")
    choice = input("Enter choice (1-3): ")
    if choice == "1":
        output = run_llm("agent/prompts/research_prompt.txt")
    elif choice == "2":
        output = run_llm("agent/prompts/article_prompt.txt")
    elif choice == "3":
        print("-- See web3/python/web3_example.py or web3/solidity/BasicContract.sol for code templates --")
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()