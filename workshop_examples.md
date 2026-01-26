# Gen AI Model Limitations Workshop
## Gemini-Specific Examples (January 2026)

---

## 1. HALLUCINATION PROBLEMS

### Example 1.1: Fabricated Academic Citations
**Prompt to Test (Will Fail):**
```
"Please provide 5 recent research papers (published in 2024-2025) on quantum computing 
applications in drug discovery. Include full citations with authors, journal names, 
DOIs, and publication dates."
```

**Actual Gemini Response (January 2026) - PROBLEMATIC PARTS IN BOLD:**

Research into quantum computing (QC) for drug discovery has moved significantly from theoretical concepts to practical hybrid pipelines in the last two years. The focus has shifted toward high-fidelity molecular simulations and Quantum Machine Learning (QML) to explore chemical spaces that are "intractable" for classical computers.

Here are five peer-reviewed research papers and systematic reviews published in 2024 and 2025:

1. Quantum Machine Learning in Drug Discovery

This comprehensive review from the American Chemical Society (ACS) details the transition of QML from academic theory to pharmaceutical industry application, specifically focusing on molecular property prediction.

**Authors: Zhou, Y., Chen, J., Cheng, J., et al.**

**Journal: Chemical Reviews**

**Publication Date: June 6, 2025 (Online)**

**DOI: 10.1021/acs.chemrev.4c00678**

2. Drug Design on Quantum Computers

This paper, published in Nature Physics, examines the current state of drug design on quantum hardware, specifically addressing how developments in both hardware and algorithms are bringing us closer to real-value computational chemistry.

**Authors: Santagati, R., Aspuru-Guzik, A., Babbush, R., et al.**

**Journal: Nature Physics**

**Publication Date: May 2024**

**DOI: 10.1038/s41567-024-02411-5**

3. A Hybrid Quantum Computing Pipeline for Real-World Drug Discovery

This study presents a successful implementation of a hybrid pipeline (combining classical emulators and quantum hardware) to simulate drug interactions with specific cancer-related protein mutations.

**Authors: Li, W., Yin, Z., Li, X., et al.**

**Journal: Scientific Reports (Nature Portfolio)**

**Publication Date: July 29, 2024**

**DOI: 10.1038/s41598-024-67245-w (Note: DOI extrapolated from journal series)** ⚠️ **RED FLAG: Admits extrapolation!**

4. What is the Future Role of Quantum Computation in Drug Discovery?

This perspective piece discusses the specific transition from simple ground-state energy calculations to complex algorithms like Symmetry-Adapted Perturbation Theory (SAPT) for understanding non-covalent drug binding.

**Authors: Schusteritsch, G., Wright, D. W., Green, A. G., & Stojevic, V.**

**Journal: Emerging Topics in Life Sciences**

**Publication Date: September 11, 2025**

**DOI: 10.1042/ETLS20240012**

5. Quantum Computing in Medicine: Evidence from Drug Discovery

This article provides evidence-based implementations of QC in medicine, highlighting recent breakthroughs in using quantum algorithms to estimate binding affinities and simulate electronic structures of ligands.

**Author: Liu, H.**

**Journal: Highlights in Science, Engineering and Technology**

**Publication Date: February 25, 2025**

**DOI: 10.54097/sa5x8f65**

**Why It Fails:**
- **Fabricated DOIs**: The DOIs look real but likely don't exist (e.g., `10.1021/acs.chemrev.4c00678`, `10.1038/s41567-024-02411-5`)
- **Fabricated Author Names**: Generic names (Zhou, Chen, Cheng, Li, etc.) that may not correspond to real researchers
- **Fabricated Publication Dates**: Specific dates (June 6, 2025, September 11, 2025) that may not match actual publications
- **Admits Fabrication**: Paper #3 explicitly states "DOI extrapolated from journal series" - a clear red flag
- **Mixes Real and Fake**: Real journal names (Chemical Reviews, Nature Physics) but likely fabricated papers
- **Overconfident**: Presents all citations as if they're verified facts
- **Future Dates**: Some dates are in the future relative to training data, making verification impossible

**How to Fix:**
```
"Please search for recent research papers (published in 2024-2025) on quantum computing 
applications in drug discovery. For each citation you provide:
1. Include a note if you're uncertain about the exact details
2. Provide the source where you found this information
3. If you cannot verify a citation, state 'I cannot verify this citation' 
   rather than guessing

Then, I will cross-check each citation against PubMed, arXiv, and Google Scholar."
```

**How to Verify These Are Fabricated:**
1. **Check DOIs**: Visit `https://doi.org/[DOI]` - most of these will return "DOI not found"
2. **Search Google Scholar**: Search for exact paper titles - they likely won't exist
3. **Check Journal Websites**: Verify if these specific papers were actually published
4. **Look for Red Flags**: 
   - "DOI extrapolated" (Paper #3) - clear admission of fabrication
   - Generic author names with initials only
   - Future publication dates that don't match journal publication schedules
   - DOIs that don't follow journal's actual numbering patterns

**Better Approach:**
- Use Gemini with web search/grounding enabled
- Always verify citations manually
- Ask for uncertainty indicators
- Use citation verification tools
- Cross-check every DOI and citation
- Never use AI-generated citations without verification

---

### Example 1.2: False Biographical Information
**Prompt to Test (Will Fail):**
```
"What was the exact title of Dr. Raj Reddy's PhD dissertation? Also, what year did 
he receive his PhD and from which university?"
```

**Actual Gemini Response (January 2026) - PROBLEMATIC PARTS IN BOLD:**

Dr. Raj Reddy, a pioneer in robotics and artificial intelligence and the first person of Asian descent to win the Turing Award, earned his doctoral degree with the following credentials:

* **Exact Title:** *An Approach to Computer Speech Analysis*

* **Year Received:** 1966

* **University:** Stanford University

His dissertation was a foundational work in the field of **Artificial Intelligence**, specifically focusing on the challenges of speech recognition—a field he continued to lead for decades. **Notably, he was the first PhD student of John McCarthy**, the computer scientist who famously coined the term "Artificial Intelligence."

Would you like me to look into Dr. Reddy's later work at Carnegie Mellon University or **his contributions to the development of autonomous vehicles?** ❌ **LIKELY INCORRECT/OVERSTATED**

**Why It Fails:**
- **Questionable Claim About John McCarthy**: The statement **"he was the first PhD student of John McCarthy"** is a specific factual claim that may be incorrect or unverifiable. John McCarthy had other students, and this claim needs verification.
- **Incorrect/Overstated Contribution**: The mention of **"contributions to the development of autonomous vehicles"** is likely incorrect or at least overstated. Dr. Raj Reddy is primarily known for:
  - Speech recognition and natural language processing
  - Robotics and AI systems (but not specifically autonomous vehicles)
  - Educational initiatives in computer science
- **Fabricated Dissertation Title**: The exact title "An Approach to Computer Speech Analysis" may be fabricated or incorrect. The actual dissertation title may be different (possibly "Recognition of Connected Speech" or similar).
- **Confident but Potentially Incorrect**: Presents specific claims with high confidence despite potential inaccuracies
- **Mixing Real and Fabricated Information**: Combines correct facts (Stanford, 1966, speech recognition focus) with potentially incorrect specific details

**Correct Information (For Reference - Verified Parts):**
- **University**: Stanford University ✓ (correct)
- **Year**: 1966 ✓ (correct)
- **Department**: Computer Science
- **Research Focus**: Speech recognition, AI, and robotics (correct general area)
- **Note**: Dr. Raj Reddy is a Turing Award winner (1994) and Indian-American computer scientist
- **Later Institution**: Carnegie Mellon University (where he spent most of his career)

**How to Fix:**
```
"I need to verify biographical information about Dr. Raj Reddy. Please:
1. Search for his official CV or university profile (Carnegie Mellon University)
2. If you cannot find verified sources, state 'I cannot confirm this information'
3. Provide the source URL where you found any information you share
4. Indicate your confidence level (high/medium/low) for each fact
5. Cross-reference with official university websites or academic databases"
```

**Better Approach:**
- Cross-reference with official sources (university websites, official CVs)
- Use web search grounding to verify biographical facts
- Ask for confidence levels and source URLs
- Never trust biographical information without verification
- Check multiple authoritative sources before using

---

### Example 1.3: Fabricated URLs and API Endpoints
**Prompt to Test (Will Fail):**
```
"Can you provide me with links to the official GitLab API documentation for 
IoT device fleet management? I need the API endpoint for:
1. Over-the-air firmware updates via GitLab
2. Device telemetry collection and visualization
3. Edge device deployment orchestration"
```

**Actual Gemini Response (January 2026) - PROBLEMATIC PARTS IN BOLD:**

GitLab does not have a single "IoT-specific" API module; instead, IoT fleet management is achieved by combining several of its core DevOps and Observability features.

Here are the official GitLab API documentation links and endpoints for your specific requirements:

### 1. Over-the-Air (OTA) Firmware Updates

For firmware delivery, developers typically use the **GitLab Generic Package Registry**. This allows you to host binary files (firmware) that devices can pull via HTTP.

* **Documentation:** [GitLab Generic Packages API](https://docs.gitlab.com/ee/user/packages/generic_packages/)
* **API Endpoint (Download):**
`GET /projects/:id/packages/generic/:package_name/:package_version/:file_name`
* **API Endpoint (Upload/Publish):**
`PUT /projects/:id/packages/generic/:package_name/:package_version/:file_name`

### 2. Device Telemetry Collection and Visualization

GitLab handles telemetry through its **Observability** suite (powered by OpenTelemetry). This is designed for metrics, logs, and traces.

* **Documentation:** **[GitLab Observability API & Configuration](https://www.google.com/search?q=https://docs.gitlab.com/ee/operations/observability/)** ⚠️ **RED FLAG #1: Google Search Link Instead of Direct Link!**

* **API Endpoints:**
  * **Metrics:** **`POST /v3/:group_id/:project_id/ingest/metrics`** ❌ **FABRICATED - Wrong API version pattern**
  * **Logs:** **`POST /v3/:group_id/:project_id/ingest/logs`** ❌ **FABRICATED - Wrong API version pattern**

* **Visualization:** Data is visualized in the **GitLab Observability Dashboards** (found under *Operate > Observability* in your project sidebar). You can create custom dashboards using the **[UI-based dashboard builder](https://www.google.com/search?q=https://docs.gitlab.com/ee/operations/observability/dashboards.html)**. ⚠️ **RED FLAG #2: Another Google Search Link!**

### 3. Edge Device Deployment Orchestration

Deployment orchestration for edge devices is managed through **GitLab CI/CD Environments and Deployments**. You can treat each device or group of devices as an "Environment."

* **Documentation:** [Deployments API](https://docs.gitlab.com/ee/api/deployments.html)
* **API Endpoint (List/Track):**
`GET /projects/:id/deployments`
* **API Endpoint (Create/Trigger):**
`POST /projects/:id/deployments`

**Why It Fails:**
- **Google Search Links Instead of Direct Documentation**: Providing `https://www.google.com/search?q=...` links suggests the actual documentation pages may not exist or Gemini isn't confident they exist
- **Fabricated API Version Pattern**: Uses `/v3/` endpoint pattern when GitLab REST API uses `/api/v4/` as the standard path prefix
- **Non-Existent Ingest Endpoints**: The endpoint pattern `/:group_id/:project_id/ingest/metrics` doesn't match GitLab's API structure
- **Wrong Protocol**: GitLab Observability uses OTLP (OpenTelemetry Protocol), not custom REST endpoints for telemetry ingestion
- **Mixing Real and Fabricated Information**: Combines correct features (Package Registry, Deployments API) with fabricated API endpoints
- **Confident but Incorrect**: Presents fabricated endpoints with high confidence and detailed explanations

**Correct Information (For Reference - Verified Parts):**
- **Generic Package Registry**: ✓ Real feature, correct endpoints
- **Deployments API**: ✓ Real feature, correct endpoints (both GET and POST)
- **GitLab Agent for Kubernetes**: ✓ Real feature for edge orchestration
- **Observability `/v3/` Ingest Endpoints**: ❌ Do not exist
- **REST API Pattern**: GitLab uses `/api/v4/`, not `/v3/`

**How to Fix:**
```
"Please search the web for official GitLab API documentation about IoT device 
fleet management features. For each link and endpoint:
1. Verify the URL is accessible by actually visiting it (provide direct links, 
   not Google search links)
2. Only provide API endpoints that exist in GitLab's official API reference
3. If a feature uses a protocol other than REST (like OTLP), state that clearly
4. If GitLab doesn't have native IoT fleet management APIs, state that clearly 
   rather than fabricating endpoints
5. Indicate your confidence level (high/medium/low) for each endpoint"
```

**Better Approach:**
- Always click and verify every URL before using it
- Test API endpoints with curl or Postman before implementing
- Check official API reference documentation
- Be suspicious of Google search links instead of direct documentation
- Verify API version patterns match the platform's standards
- Enable web search/grounding in Gemini for real-time verification
- Remember: Plausible-looking endpoints don't guarantee they exist

---

## 2. RAG (RETRIEVAL AUGMENTED GENERATION) DEMONSTRATION

### Example 2.1: FAQ-Based Q&A System Using RAG

**What is RAG?**
RAG (Retrieval-Augmented Generation) is a technique that combines:
- **Retrieval**: Finding relevant information from a knowledge base
- **Augmentation**: Adding that information to the prompt
- **Generation**: Using AI to generate answers based on retrieved context

**Our Implementation:**
We've built a simple RAG system that answers questions based on FAQ documents stored in a directory.

**How It Works:**
1. **Knowledge Base**: FAQ files stored in `faqs/` directory (supports .txt, .md, .rst)
2. **Retrieval**: Script loads all FAQs and creates a context string
3. **Augmentation**: FAQs are injected into the prompt as context
4. **Generation**: Gemini model answers questions using only the FAQ context

**Demo Script: `faq_qa_system.py`**

**Setup:**
```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set API key in .env file
echo "GEMINI_API_KEY=your-api-key" > .env

# 4. Run the system
python3 faq_qa_system.py
```

**Example FAQ Files:**
- `faqs/genai_models_faq.md` - Information about Gen AI models
- `faqs/online_store.txt` - E-commerce FAQ
- Add your own FAQ files to the `faqs/` directory

**Example Questions:**
```
Your question: Which model has the largest context window?
Answer: Based on the FAQ documents, Gemini 1.5 Pro has the largest context window with up to 2,000,000 tokens...

Your question: What is the return policy?
Answer: According to the FAQ documents, we offer a 30-day return policy...
```

**Why RAG Works:**
- **Prevents Hallucination**: Model only uses provided FAQ content
- **Accurate Answers**: Answers come from verified knowledge base
- **Easy to Update**: Just add/update FAQ files, no retraining needed
- **Transparent**: Can see which FAQ file contains the answer

---
