# Team Members
- Carlos Góngora
- Heylin Hernández

# Context

A financial solution was requested for people who don't have much knowledge on the subject. This solution would need to use Open Source tools, be understandable, and usable by anyone. This **should be a concept model for implementation**, not a final product.

## Solution and Development

We developed financial software that implements an LLM as a financial assistant to help people who use our application with their finances. Additionally, it includes features like cash flow management, purchase history, fixed expenses, income tracking, a learning section, and other application-related functionalities.
We used Astro for the visual part, TypeScript for script logic, and Python with Flask for the server and LLM implementation using an API.

# 📊 Personal Financial Management Tool Finanzer

A comprehensive web application that helps you manage your personal finances, analyze your spending habits, and learn important financial concepts.

## ✨ Features

- **Financial Dashboard**: Visualize your income, expenses, and overall financial status
- **Transaction Management**: Record and categorize your income and expenses
- **Expense Analysis**: Identify patterns in your fixed and variable expenses
- **Savings Goals**: Set and monitor your saving objectives
- **Personalized Tips**: Receive AI-based recommendations to improve your financial health
- **Learning Center**: Access information about basic financial concepts

## 🚀 Installation and Setup

Follow these steps to set up the project locally:

### 1. Backend (Python Server)

```bash
# Install Python (version 3.8 or higher)
# Download from https://www.python.org/downloads/

# Clone the repository
git clone https://github.com/CarlosGongorar/Hackaton-Slud2025.git
cd backend

# It's recommended to use a virtual environment before installing dependencies
# Install server dependencies
pip install -r requirements.txt
```
You'll need to insert a Token key to use the LLM function, you can get one for free at https://openrouter.ai/ and insert it in:

```bash
client = OpenAI(
    api_key="insert_your_openrouter_api_key_here",
    base_url="https://openrouter.ai/api/v1"
)
```

### 2. Frontend (Astro)

```bash
# Navigate to the frontend directory
cd frontend

# Install Node.js dependencies
npm install
# or if you have pnpm
pnpm install
```

### 3. Running the Application
First, run the **server (back):**
```bash
cd backend
python app.py
```
Then the front
```bash
# Start the development server
cd frontend
npm run dev
# or if you have pnpm
pnpm run dev
```

The application will be available at:
- Frontend: http://localhost:4321 (or the port Astro indicates)
- The frontend will communicate with the backend server on port 5000

## 💡 Usage

1. **Record your income**: Enter your income sources and their frequency
2. **Set up fixed expenses**: Add recurring expenses like rent, utilities, etc.
3. **Track variable expenses**: Keep control of your daily expenses
4. **Set goals**: Define how much you want to save monthly
5. **Analyze your progress**: Review AI-generated advice based on your patterns
6. **Learn concepts**: Explore the educational section to improve your financial literacy

## 🛠️ Technologies Used

- **Backend**: Python, Framework (Flask)
- **Frontend**: Astro, HTML, CSS, TypeScript

## 📞 Support

If you encounter issues during installation or use of the application:
1. Verify that you have Python 3.8+ and Node.js installed
2. Check that all installation steps have been completed correctly
3. Ensure there are no port conflicts (5000 and 4321) if not change the server port
