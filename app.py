"""
Linear Search Visualization App
CISC 121 - Queen's University
Author: Walelign Sumoro

This app demonstrates the Linear Search algorithm step-by-step.
Users can input a list of numbers and a target value to search for.
"""

import gradio as gr


def linear_search(numbers_input, target_input):
    """
    Performs linear search on a list of numbers and returns step-by-step results.
    
    Args:
        numbers_input (str): Comma-separated string of numbers
        target_input (str): The target number to search for
    
    Returns:
        str: Step-by-step search process and final result
    """
    
    # Input validation
    try:
        # Convert the comma-separated input string into a list of integers
        numbers = [int(num.strip()) for num in numbers_input.split(',')]
        target = int(target_input.strip())
    except ValueError:
        return "❌ Error: Please enter valid numbers separated by commas."
    
    # Check if the list is empty
    if len(numbers) == 0:
        return "❌ Error: The list cannot be empty."
    
    # Initialize the result string to store step-by-step output
    result = f"🔍 **Searching for {target} in the list: {numbers}**\n\n"
    result += "=" * 50 + "\n\n"
    
    # Linear Search Algorithm
    # Loop through each element in the list
    for index in range(len(numbers)):
        current_element = numbers[index]
        
        # Display current step
        result += f"**Step {index + 1}:** Checking index {index} → Value: {current_element}\n"
        
        # Compare current element with target
        if current_element == target:
            # Target found!
            result += f"   ✅ **Match found!**\n\n"
            result += "=" * 50 + "\n\n"
            result += f"🎉 **SUCCESS!** Target {target} found at **index {index}**\n"
            result += f"📊 **Total comparisons made:** {index + 1}"
            return result
        else:
            # Target not found at this index, continue searching
            result += f"   ❌ Not a match, continuing...\n\n"
    
    # If we've gone through the entire list without finding the target
    result += "=" * 50 + "\n\n"
    result += f"😞 **Target {target} was NOT found in the list.**\n"
    result += f"📊 **Total comparisons made:** {len(numbers)}"
    
    return result


def create_interface():
    """
    Creates the Gradio interface for the Linear Search app.
    """
    
    # Create the interface with custom styling
    with gr.Blocks(theme=gr.themes.Soft(), title="Linear Search Visualizer") as app:
        
        # Header
        gr.Markdown(
            """
            # 🔍 Linear Search Visualization App
            ### CISC 121 - Queen's University
            
            **What is Linear Search?**  
            Linear Search is a simple searching algorithm that checks each element in a list 
            one by one until it finds the target value or reaches the end of the list.
            
            **Time Complexity:** O(n) - where n is the number of elements in the list
            """
        )
        
        gr.Markdown("---")
        
        # Input section
        gr.Markdown("### 📝 Enter Your Data")
        
        with gr.Row():
            with gr.Column():
                numbers_input = gr.Textbox(
                    label="List of Numbers",
                    placeholder="Example: 5, 12, 8, 3, 19, 7",
                    info="Enter numbers separated by commas"
                )
            
            with gr.Column():
                target_input = gr.Textbox(
                    label="Target Number",
                    placeholder="Example: 8",
                    info="Enter the number you want to find"
                )
        
        # Search button
        search_button = gr.Button("🚀 Start Search", variant="primary", size="lg")
        
        gr.Markdown("---")
        
        # Output section
        gr.Markdown("### 📊 Search Results")
        output = gr.Textbox(
            label="Step-by-Step Process",
            lines=15,
            max_lines=20,
            show_copy_button=True
        )
        
        # Examples section
        gr.Markdown("---")
        gr.Markdown("### 💡 Try These Examples")
        
        gr.Examples(
            examples=[
                ["10, 25, 30, 45, 50, 65", "30"],
                ["5, 12, 8, 3, 19, 7", "19"],
                ["100, 200, 300, 400, 500", "350"],
                ["1, 2, 3, 4, 5, 6, 7, 8, 9, 10", "1"],
                ["15, 22, 8, 33, 41, 17, 9", "9"]
            ],
            inputs=[numbers_input, target_input],
            label="Click an example to load it"
        )
        
        # Footer
        gr.Markdown(
            """
            ---
            **Author:** Walelign Sumoro | **Course:** CISC 121 | **Institution:** Queen's University  
            *This app demonstrates Linear Search with step-by-step visualization for educational purposes.*
            """
        )
        
        # Connect the button to the search function
        search_button.click(
            fn=linear_search,
            inputs=[numbers_input, target_input],
            outputs=output
        )
    
    return app


# Main execution
if __name__ == "__main__":
    # Create and launch the app
    app = create_interface()
    app.launch()
