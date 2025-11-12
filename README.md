# Linear Search Visualization App

## Demo Screenshot

![Linear Search Demo](screenshot.png)



---

## Problem Breakdown & Computational Thinking

This project demonstrates the **Linear Search algorithm** using the four pillars of computational thinking:

### 🧩 **Decomposition**
Breaking the problem into smaller, manageable steps:
- **Step 1:** Accept user input (list of numbers and target value)
- **Step 2:** Validate and parse the input data
- **Step 3:** Iterate through each element in the list
- **Step 4:** Compare each element with the target value
- **Step 5:** Display results (found at index or not found)
- **Step 6:** Show step-by-step process for educational purposes

### 🔁 **Pattern Recognition**
Identifying repeating patterns in the algorithm:
- The algorithm repeats the same comparison process for each element
- Each iteration follows: **access element → compare with target → decide next action**
- The pattern continues until either the target is found or the list ends

### 🎯 **Abstraction**
Simplifying complexity by hiding unnecessary details:
- Users don't need to understand loops or indexing
- The internal iteration process is abstracted into clear "Step 1, Step 2..." messages
- Complex programming logic is presented as simple, readable output
- Focus on **what** the algorithm does, not **how** Python implements it

### 📋 **Algorithm Design**
The step-by-step flow of the Linear Search algorithm:

```
START
  ↓
INPUT: Get list of numbers and target value
  ↓
VALIDATE: Check if inputs are valid numbers
  ↓
INITIALIZE: Set index to 0
  ↓
LOOP: For each element in the list
  ├─→ COMPARE: Does current element = target?
  │     ├─→ YES: Return "Found at index [i]" + STOP
  │     └─→ NO: Move to next element
  ↓
END OF LIST: Return "Not found"
  ↓
DISPLAY: Show all steps and final result
  ↓
END
```

**Algorithm Characteristics:**
- **Time Complexity:** O(n) - Linear time (checks each element once)
- **Space Complexity:** O(1) - Constant space (no extra data structures)
- **Best Case:** O(1) - Target is the first element
- **Worst Case:** O(n) - Target is the last element or not present

---

## Steps to Run

### Option 1: Run Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Open in browser:**
   - The app will automatically open in your default browser
   - Or manually visit: `http://localhost:7860`

### Option 2: Run on Hugging Face Spaces

Simply click the Hugging Face link below to use the app online without any installation!

---

## Hugging Face Link

🚀 **Live App:** [https://WaliSumoro-Linear-Search.hf.space](https://WaliSumoro-Linear-Search.hf.space)


---

## Features

✨ **Interactive Interface:** User-friendly Gradio interface with clear input fields  
📊 **Step-by-Step Visualization:** Shows every comparison made during the search  
🎯 **Educational Focus:** Designed to help understand how Linear Search works  
✅ **Error Handling:** Validates user input and provides helpful error messages  
💡 **Example Cases:** Pre-loaded examples for quick testing  
🔍 **Detailed Output:** Shows total comparisons and search results clearly

---

## Why I Chose Linear Search

I selected **Linear Search** for this project because:

1. **Simplicity:** It's the most straightforward searching algorithm, perfect for demonstrating fundamental concepts
2. **Educational Value:** Easy to visualize and understand, making it ideal for teaching
3. **Real-World Relevance:** Used in unsorted lists and small datasets
4. **Foundation:** Understanding Linear Search is essential before learning more complex algorithms like Binary Search

---

## Testing & Verification

The app has been tested with various scenarios:

| Test Case | Input List | Target | Expected Result | Status |
|-----------|------------|--------|-----------------|--------|
| Target Found (Beginning) | 1,2,3,4,5 | 1 | Found at index 0 | ✅ Pass |
| Target Found (Middle) | 10,25,30,45,50 | 30 | Found at index 2 | ✅ Pass |
| Target Found (End) | 5,12,8,3,19 | 19 | Found at index 4 | ✅ Pass |
| Target Not Found | 100,200,300 | 150 | Not found | ✅ Pass |
| Single Element (Found) | 42 | 42 | Found at index 0 | ✅ Pass |
| Single Element (Not Found) | 42 | 10 | Not found | ✅ Pass |
| Invalid Input | abc,def | 5 | Error message | ✅ Pass |
| Empty Input | (empty) | 5 | Error message | ✅ Pass |

---

## Technologies Used

- **Python 3.x** - Programming language
- **Gradio 4.44.0** - UI library for creating the web interface
- **Hugging Face Spaces** - Deployment platform

---

## Author & Acknowledgment

**Author:** Walelign Sumoro  
**Course:** CISC 121 - Introduction to Computer Science  
**Institution:** Queen's University  
**Semester:** Fall 2024

### Acknowledgments

- Thanks to the CISC 121 teaching team for providing clear project guidelines
- Inspired by VisuAlgo and other algorithm visualization tools
- Built with Gradio for easy deployment and sharing

---

## License

This project is created for educational purposes as part of CISC 121 coursework at Queen's University.

---

*Last Updated: November 2024*
