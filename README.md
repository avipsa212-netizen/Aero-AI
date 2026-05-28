# ✈️ Aero AI: Passenger Sentiment & Experience Automation Engine

An intelligent data processing pipeline designed for travel providers and aviation operations to automatically ingest raw passenger feedback and extract clean, multi-layered structured analytics.

## 🛠️ System Architecture & Workflow
1. **Data Ingestion:** Extracts raw, unstructured text communications, customer reviews, or travel flight logs.
2. **Analysis Layer:** Integrates the `google-genai` SDK with the `gemini-2.5-flash` model using deterministic configurations to parse natural language feedback.
3. **Structured Export:** Generates validated JSON structures that can be seamlessly routed into corporate operations dashboards or real-time relational ledgers.

## 📊 Analytics & Extraction Matrix
The engine dynamically deep-dives into raw text arrays to distill highly granular operational data points:
* **Sentiment Tracking:** Evaluates customer satisfaction trends using targeted sentiment scoring metrics.
* **Operational Bottleneck Spotting:** Automatically flags systemic friction points such as baggage handling delays, customer service issues, ticketing bugs, or in-flight amenity failures.
* **Granular Service Ratings:** Evaluates specific categories (e.g., staff behavior, cleanliness, cabin comfort) from native paragraphs.
* **Actionable Summaries:** Compresses lengthy paragraphs into direct executive takeaway summaries for operational review.

## 🚀 How to Run
1. Verify your dependencies are installed:
   ```bash
   pip install google-genai
   Set your Google AI Studio API key in the designated placeholder within main.py:

2.Python
MY_API_KEY = "YOUR_API_KEY_HERE"
Execute the pipeline from your terminal:

3.Bash
python main.py
