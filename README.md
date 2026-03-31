# 🚀 Getting Started - Local Installation Guide
## 📋 Prerequisites
Before you start, make sure you have:
- **Python 3.7 or higher** installed on your computer
- **Git** (to clone the repository)
- A terminal/command prompt window

### Check Your Python Installation
Open your terminal/command prompt and run:
```bash
python --version
```
You should see a version number like `Python 3.9.x` or higher. If not -- install a newer version

---

## 🔧 Step-by-Step Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/plumbusp/Freepress_source_ranking_helper_tool.git
cd Freepress_source_ranking_helper_tool
```
### Step 2: Install Required Packages
```bash
pip install flask pandas
```
(use virtual environment if needed)

This installs:
- **Flask** - The web framework that powers the app
- **Pandas** - For reading and processing CSV data files

### Step 4: Run the Application
```bash
python app.py
```

You should see output like:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

---

## 🌐 Access Your Local Website

1. Open your web browser (Chrome, Firefox, Safari, etc.)
2. Go to: **http://localhost:5000** or **http://127.0.0.1:5000**
3. You'll see the news source evaluation dashboard

---

## 🛠️ What You Can Do

### View Top 10 Sources
The homepage automatically displays:
- A gauge showing the average political bias of top 10 news sources
- Factual reporting accuracy percentage
- Sources analyzed

### Check Individual Sources
1. Enter a source name in the text field (e.g., "Reuters", "BBC News", "The Guardian")
2. Click **Submit**
3. View the individual source's bias and factual reporting score

---

## 🛑 How to Stop the Application

In your terminal, press: **Ctrl+C** (Windows/Linux) or **Cmd+C** (macOS)
This will stop the server and return you to your command prompt.
---

## 📁 Project Structure
```
Freepress_source_ranking_helper_tool/
│
├── app.py                    # Main application file
├── dataHanlder.py           # Data processing logic
├── mbfc.csv                 # Media Bias/Fact Check data
├── allsides_data.csv        # AllSides data source
├── templates/
│   └── main.html            # Web page template
└── static/
    └── styles.css           # Styling for the webpage
```

---

## ❓ Troubleshooting

### Issue: "Command not found: python"
**Solution:** Python may not be in your system PATH. Try `python3` instead of `python`

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution:** Make sure you:
1. Created and activated the virtual environment
2. Ran `pip install flask pandas` while the environment is active

### Issue: "Port 5000 is already in use"
**Solution:** Either:
- Close other applications using that port
- Modify `app.py` line 59 to use a different port: `app.run(debug=True, port=5001)`

### Issue: "CSV file not found"
**Solution:** Make sure you're running `python app.py` from the project root directory (where the CSV files are located)

---

## 📝 Next Steps

Once the app is running, you can:
- Explore different news sources
- Modify the list of sources in `app.py` (lines 6-17)
- Customize the styling in `static/styles.css`
- Extend the functionality by editing `app.py` and `dataHanlder.py`

---

## 🤝 Need Help?

If something isn't working:
1. Make sure all commands were typed exactly as shown
2. Check that your terminal shows `(venv)` when the virtual environment is active
3. Verify you're in the correct project directory
4. Check the terminal output for error messages


