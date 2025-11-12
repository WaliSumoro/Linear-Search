# 🚀 How to Deploy Your Linear Search App to Hugging Face Spaces

This guide will walk you through deploying your Linear Search visualization app to Hugging Face Spaces step-by-step.

---

## Prerequisites

1. A Hugging Face account (free) - Sign up at https://huggingface.co/join
2. Your project files: `app.py`, `requirements.txt`, and `README.md`

---

## Step-by-Step Deployment Guide

### Step 1: Create a Hugging Face Account
1. Go to https://huggingface.co/join
2. Sign up with your email or GitHub account
3. Verify your email address
4. Log in to your account

### Step 2: Create a New Space
1. Click on your profile picture (top right corner)
2. Select **"New Space"** from the dropdown menu
3. You'll be taken to the Space creation page

### Step 3: Configure Your Space
Fill in the following details:

1. **Space name:** `linear-search-app` (or any name you prefer)
   - This will be part of your URL: `huggingface.co/spaces/YOUR_USERNAME/linear-search-app`

2. **License:** Select `mit` (MIT License) or any open-source license

3. **Select the Space SDK:** Choose **"Gradio"**
   - This is crucial! Make sure "Gradio" is selected, not Streamlit or Static

4. **Space hardware:** Select **"CPU basic - Free"**
   - The free tier is sufficient for this project

5. **Visibility:** Choose **"Public"** 
   - This makes your app accessible to anyone with the link

6. Click **"Create Space"** button at the bottom

### Step 4: Upload Your Files
After creating the Space, you'll see an empty repository. Now upload your files:

#### Method A: Upload Files via Web Interface (Easiest)
1. Click on **"Files"** tab (if not already there)
2. Click **"Add file"** → **"Upload files"**
3. Drag and drop or select these three files:
   - `app.py`
   - `requirements.txt`
   - `README.md`
4. At the bottom, write a commit message like: `Initial commit - Linear Search app`
5. Click **"Commit changes to main"**

#### Method B: Upload via Git (Advanced)
If you're comfortable with Git:

```bash
# Clone your Space repository
git clone https://huggingface.co/spaces/YOUR_USERNAME/linear-search-app
cd linear-search-app

# Copy your files
cp /path/to/your/app.py .
cp /path/to/your/requirements.txt .
cp /path/to/your/README.md .

# Commit and push
git add .
git commit -m "Initial commit - Linear Search app"
git push
```

### Step 5: Wait for Build
1. After uploading, Hugging Face will automatically start building your Space
2. You'll see a **"Building"** status at the top of the page
3. This usually takes 1-3 minutes
4. Watch the build logs (click "Show logs" if available) to see progress

### Step 6: Test Your Deployed App
1. Once the build is complete, you'll see **"Running"** status
2. Your app will appear in an embedded iframe on the page
3. Test it by:
   - Entering a list of numbers: `10, 25, 30, 45, 50`
   - Entering a target: `30`
   - Clicking "🚀 Start Search"
4. Verify that the step-by-step output appears correctly

### Step 7: Share Your App
Your app is now live! Share it using:

**Public URL format:**
```
https://huggingface.co/spaces/YOUR_USERNAME/linear-search-app
```

**Direct embed URL (if needed):**
```
https://YOUR_USERNAME-linear-search-app.hf.space
```

### Step 8: Update Your README
1. Go back to your local README.md file
2. Update the Hugging Face Link section with your actual URL:
   ```markdown
   🚀 **Live App:** [Linear Search Visualizer on Hugging Face](https://huggingface.co/spaces/YOUR_USERNAME/linear-search-app)
   ```
3. Upload the updated README.md to your Space

### Step 9: Add a Screenshot (Optional but Recommended)
1. Open your deployed app
2. Take a screenshot showing:
   - The input fields with sample data
   - The step-by-step search results
3. Save it as `demo.png` or `demo.gif`
4. Upload it to your Space repository
5. Update README.md to reference it: `![Linear Search Demo](demo.png)`

---

## Troubleshooting Common Issues

### Issue 1: Build Fails with "ModuleNotFoundError"
**Solution:** Check your `requirements.txt` file has:
```
gradio==4.44.0
```

### Issue 2: App Shows "Space is Loading..."
**Solution:** 
- Wait 2-3 minutes for initial build
- Check build logs for errors
- Refresh the page

### Issue 3: App Doesn't Display Properly
**Solution:**
- Make sure you selected "Gradio" as the SDK, not Streamlit
- Verify `app.py` has `app.launch()` at the end

### Issue 4: Permission Denied
**Solution:**
- Make sure your Space visibility is set to "Public"
- Check that you're logged in

### Issue 5: Changes Not Appearing
**Solution:**
- After uploading new files, wait for rebuild
- Hard refresh your browser (Ctrl+Shift+R or Cmd+Shift+R)
- Check that you committed the changes

---

## Submitting to OnQ

For your CISC 121 submission, you need to provide TWO links:

### 1. GitHub Repository Link
Create a GitHub repository with your project files:
1. Go to https://github.com/new
2. Create a new repository (name it `cisc121-linear-search`)
3. Upload your files: `app.py`, `requirements.txt`, `README.md`
4. Copy the repository URL: `https://github.com/YOUR_USERNAME/cisc121-linear-search`

### 2. Hugging Face Space Link
Use the link from Step 7 above:
```
https://huggingface.co/spaces/YOUR_USERNAME/linear-search-app
```

**Submit BOTH links on OnQ as specified in your project guidelines.**

---

## Tips for Success

✅ **Test locally first** - Run `python app.py` locally before deploying  
✅ **Use clear names** - Choose descriptive names for your Space  
✅ **Keep it simple** - Don't modify files after they work locally  
✅ **Document well** - Your README should be comprehensive  
✅ **Take screenshots** - Visual documentation helps with grading  
✅ **Test thoroughly** - Try all the example inputs on your deployed app  
✅ **Check mobile** - Make sure your app works on different devices  

---

## Additional Resources

- **Gradio Documentation:** https://www.gradio.app/docs
- **Hugging Face Spaces Guide:** https://huggingface.co/docs/hub/spaces
- **Gradio Examples:** https://www.gradio.app/guides
- **Course-recommended blog:** https://medium.com/@turna.fardousi/build-share-python-apps-instantly-with-gradio-and-hugging-face-cb36d100d5e9

---

## Need Help?

- **Hugging Face Community:** https://discuss.huggingface.co/
- **Gradio Discord:** https://discord.gg/gradio
- **Your TAs and Professor** - Don't hesitate to ask during office hours!

---

**Good luck with your deployment! 🎉**

*Remember: The goal is to create something that helps others learn Linear Search. Focus on clarity and educational value!*
