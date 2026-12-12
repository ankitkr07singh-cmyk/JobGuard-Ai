import time
from adaption import Adaption

client = Adaption(api_key="YOUR_API_KEY")

# Step 1: Invent the dataset
dataset = client.datasets.invent(
    rows=1000,
    name="job_posting_fraud_eval",
    training_type="instruction_dataset",
    domains=["career_workplace", "technology"],
    subdomains=["technology.cybersecurity", "career_workplace.job_search"],
    dataset_prompt="This dataset consists of realistic job and internship postings paired with structured fraud-risk assessments designed to help applicants detect recruitment scams. The postings span multiple industries and work arrangements, including software engineering, data entry, remote work, marketing, and campus internships. Each corresponding evaluation analyzes the listing for scam indicators—such as upfront fees, off-platform communication via messaging apps, unrealistic compensation, extreme urgency, or requests for sensitive personal information—and produces a structured risk evaluation with actionable advice.\n\n### Constraints\n\n#### Prompt constraints\n- Must present a realistic job or internship posting covering domains such as software engineering, data entry, remote work, marketing, or campus internships.\n\n#### Completion constraints\n- Must evaluate the posting for recruitment scam indicators (including registration/training fees, WhatsApp/Telegram-only contact, unrealistic pay with no experience required, high-pressure urgency, or requests for sensitive IDs/bank details).\n- Must output a risk level categorized as low risk, medium risk, or high risk.\n- Must output a numeric risk score ranging from 0 to 100.\n- Must identify and list specific matched red flags.\n- Must provide a clear, actionable explanation tailored for students and job seekers.",
)
dataset_id = dataset.id

# Step 2: Wait for the dataset to be ready
status = client.datasets.wait_for_completion(dataset_id, timeout=4 * 3600)
if status.status == "failed":
    err = status.error_data
    msg = (err and err.message) or "unknown error"
    raise RuntimeError(f"Generation failed: {msg}")

# Step 3: Review results
summary = client.datasets.get(dataset_id).evaluation_summary
if summary and summary.grade_before and summary.grade_after:
    print(f"Quality: {summary.grade_before} → {summary.grade_after}")
if summary and summary.improvement_percent is not None:
    print(f"Improvement: {summary.improvement_percent:.0f}%")

# Step 4: Download
client.datasets.download(dataset_id).write_to_file("dataset.csv")

# Step 5: Train with AutoScientist
run = client.autoscientist.create(
    dataset_id=dataset_id,
    augmentation_domain_rows=4500,
    augmentation_general_rows=9500,
    target_win_rate=0.9,
)

run = client.autoscientist.wait_for_completion(run.id)
print(f"{run.status} — best win rate: {run.best_win_rate}")

# Step 6: Download the best adapter
if run.download_available:
    client.autoscientist.download(run.id).write_to_file("adapter.tar.gz")
