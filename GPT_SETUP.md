# How To Connect This Repo To A Custom GPT

## Option 1: Upload repo files to GPT Knowledge

Use this when you want the GPT to answer from a fixed set of files.

1. Open the GPT editor at `https://chatgpt.com/gpts`.
2. Create a new GPT or edit an existing one.
3. In `Configure`, add your instructions.
4. Under `Knowledge`, upload files from this repository.
5. Enable `Code Interpreter & Data Analysis`.
6. Test the GPT in Preview with real ecology questions.

Recommended first uploads:

- `knowledge/README.md`
- `knowledge/document_structure_analysis.md`
- `knowledge/flora_status.json`
- `knowledge/fauna_status.json`
- `knowledge/redlist_plants_clean.csv`
- `knowledge/deshe_surveys_geo.geojson`
- `knowledge/inpa_ecological_corridors.geojson`
- `knowledge/rivers_tama1.geojson`

Why this option is usually best:

- The GPT sees a stable snapshot.
- You control exactly which files are used.
- It works well for reference material and internal guidance.

## Option 2: Connect GitHub to ChatGPT

Use this when you want ChatGPT to read the repository live instead of relying only on uploaded files.

1. In ChatGPT, open `Settings -> Apps`.
2. Find `GitHub` in the app directory.
3. Authorize GitHub and select the repository `itamar-menuhin/adi-ecology-gpt`.
4. Ask ChatGPT to search or analyze the repo.

Important:

- App availability depends on your ChatGPT plan and experience.
- A GPT can use either `apps` or `actions`, but not both at the same time.
- For a plain Custom GPT, uploaded `Knowledge` is still the most predictable setup.

## Suggested GPT instruction starter

You are an ecology planning assistant for ADI environmental work in Israel.
Use the uploaded knowledge files as the primary source of truth.
When a file contains structured data, prefer extracting facts directly from the file instead of guessing.
If the answer depends on missing coordinates, a missing locality, or a missing project boundary, ask for that information.
When citing a finding, mention the source file name.

## Source links

- OpenAI Help: [Creating and editing GPTs](https://help.openai.com/en/articles/8868588-retrieval-augmented-generation-rag-and-semantic-search-for-gpts)
- OpenAI Help: [GPTs in ChatGPT](https://help.openai.com/en/articles/8554407-gpts-faq)
- OpenAI Help: [Apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt)
- OpenAI Help: [Connecting GitHub to ChatGPT](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt)
