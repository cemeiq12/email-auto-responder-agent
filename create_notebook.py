import json

# Create the notebook structure
notebook = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# RAG Assignment 2: Implementing Retriever Functions - Complete Solutions\n",
                "\n",
                "This notebook contains all the solutions to the exercises in the RAG Assignment 2."
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 1 - Importing the libraries"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import joblib\n",
                "import numpy as np\n",
                "import bm25s\n",
                "import os\n",
                "from sentence_transformers import SentenceTransformer\n",
                "from utils import (\n",
                "    read_dataframe,\n",
                "    pprint, \n",
                "    generate_with_single_input, \n",
                "    cosine_similarity,\n",
                "    display_widget\n",
                ")\n",
                "import unittests"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 2 - Loading the Dataset"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "NEWS_DATA = read_dataframe(\"news_data_dedup.csv\")\n",
                "\n",
                "# Check the data structure\n",
                "pprint(NEWS_DATA[5])"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 3 - Retrieve Functions\n",
                "\n",
                "### 3.1 Query news by index"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "def query_news(indices):\n",
                "    \"\"\"\n",
                "    Retrieves elements from a dataset based on specified indices.\n",
                "\n",
                "    Parameters:\n",
                "    indices (list of int): A list containing the indices of the desired elements in the dataset.\n",
                "    dataset (list or sequence): The dataset from which elements are to be retrieved. It should support indexing.\n",
                "\n",
                "    Returns:\n",
                "    list: A list of elements from the dataset corresponding to the indices provided in list_of_indices.\n",
                "    \"\"\"\n",
                "     \n",
                "    output = [NEWS_DATA[index] for index in indices]\n",
                "\n",
                "    return output"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 3.2 BM25 Retrieve"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Example of BM25 retrieve\n",
                "corpus = [x['title'] + \" \" + x['description'] for x in NEWS_DATA]\n",
                "\n",
                "# Instantiate the retriever by passing the corpus data\n",
                "BM25_RETRIEVER = bm25s.BM25(corpus=corpus)\n",
                "\n",
                "# Tokenize the chunks\n",
                "tokenized_data = bm25s.tokenize(corpus)\n",
                "\n",
                "# Index the tokenized chunks within the retriever\n",
                "BM25_RETRIEVER.index(tokenized_data)\n",
                "\n",
                "# Tokenize the same query used in the previous exercise\n",
                "sample_query = \"What are the recent news about GDP?\"\n",
                "tokenized_sample_query = bm25s.tokenize(sample_query)\n",
                "\n",
                "# Get the retrieved results and their respective scores\n",
                "results, scores = BM25_RETRIEVER.retrieve(tokenized_sample_query, k=3)\n",
                "\n",
                "print(f\"Results for query: {sample_query}\\n\")\n",
                "for doc in results[0]:\n",
                "  print(f\"Document retrieved {corpus.index(doc)} : {doc}\\n\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Exercise 1: BM25 Retrieve Function"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Use these as a global defined BM25 retriever objects\n",
                "corpus = [x['title'] + \" \" + x['description'] for x in NEWS_DATA]\n",
                "BM25_RETRIEVER = bm25s.BM25(corpus=corpus)\n",
                "TOKENIZED_DATA = bm25s.tokenize(corpus)\n",
                "BM25_RETRIEVER.index(TOKENIZED_DATA)\n",
                "\n",
                "def bm25_retrieve(query: str, top_k: int = 5):\n",
                "    \"\"\"\n",
                "    Retrieves the top k relevant documents for a given query using the BM25 algorithm.\n",
                "\n",
                "    This function tokenizes the input query and uses a pre-indexed BM25 retriever to\n",
                "    search through a collection of documents. It returns the indices of the top k documents\n",
                "    that are most relevant to the query.\n",
                "\n",
                "    Args:\n",
                "        query (str): The search query for which documents need to be retrieved.\n",
                "        top_k (int): The number of top relevant documents to retrieve. Default is 5.\n",
                "\n",
                "    Returns:\n",
                "        List[int]: A list of indices corresponding to the top k relevant documents\n",
                "        within the corpus.\n",
                "    \"\"\"\n",
                "    # Tokenize the query using the 'tokenize' function from the 'bm25s' module\n",
                "    tokenized_query = bm25s.tokenize(query)\n",
                "\n",
                "    # Use the 'BM25_RETRIEVER' to retrieve documents and their scores based on the tokenized query\n",
                "    # Retrieve the top 'k' documents\n",
                "    results, scores = BM25_RETRIEVER.retrieve(tokenized_query, k=top_k)\n",
                "\n",
                "    # Extract the first element from 'results' to get the list of retrieved documents\n",
                "    retrieved_docs = results[0]\n",
                "\n",
                "    # Convert the retrieved documents into their corresponding indices in the original corpus\n",
                "    top_k_indices = [corpus.index(doc) for doc in retrieved_docs]\n",
                "    \n",
                "    return top_k_indices\n",
                "\n",
                "# Test the function\n",
                "print(bm25_retrieve(\"What are the recent news about GDP?\"))"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 3.3 Semantic Search"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Load the pre-computed embeddings with joblib\n",
                "EMBEDDINGS = joblib.load(\"embeddings.joblib\")\n",
                "# Assign EMBEDDINGS to document_embeddings for clarity in semantic_search_retrieve\n",
                "document_embeddings = EMBEDDINGS\n",
                "\n",
                "# Load the embedding model\n",
                "model_name = os.path.join(os.environ['MODEL_PATH'],\"BAAI/bge-base-en-v1.5\" )\n",
                "model = SentenceTransformer(model_name)\n",
                "\n",
                "# Example usage\n",
                "query = \"RAG is awesome\"\n",
                "print(model.encode(query)[:40])"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Example of cosine similarity and embedding\n",
                "query1 = \"What are the primary colors\"\n",
                "query2 = \"Yellow, red and blue\"\n",
                "query3 = \"Cats are friendly animals\"\n",
                "\n",
                "query1_embed = model.encode(query1)\n",
                "query2_embed = model.encode(query2)\n",
                "query3_embed = model.encode(query3)\n",
                "\n",
                "print(f\"Similarity between '{query1}' and '{query2}' = {cosine_similarity(query1_embed, query2_embed)[0]}\")\n",
                "print(f\"Similarity between '{query1}' and '{query3}' = {cosine_similarity(query1_embed, query3_embed)[0]}\")"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Example with the full embedding\n",
                "query = \"Taylor Swift\"\n",
                "query_embed = model.encode(query)\n",
                "# The result is a matrix with one matrix per sample. Since there is only one sample (the query), it is a matrix with one matrix within.\n",
                "# This is why you need to get the first element\n",
                "similarity_scores = cosine_similarity(query_embed, EMBEDDINGS)\n",
                "similarity_indices = np.argsort(-similarity_scores) # Sort on decreasing order (sort the negative on increasing order), but return the indices\n",
                "# Top 2 indices\n",
                "top_2_indices = similarity_indices[:2]\n",
                "print(top_2_indices)\n",
                "\n",
                "# Retrieving the data\n",
                "print(query_news(top_2_indices))"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Exercise 2: Semantic Search Retrieve Function"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "def semantic_search_retrieve(query, top_k=5):\n",
                "    \"\"\"\n",
                "    Retrieves the top k relevant documents for a given query using semantic search and cosine similarity.\n",
                "\n",
                "    This function generates an embedding for the input query and compares it against pre-computed document\n",
                "    embeddings using cosine similarity. The indices of the top k most similar documents are returned.\n",
                "\n",
                "    Args:\n",
                "        query (str): The search query for which relevant documents need to be retrieved.\n",
                "        top_k (int): The number of top relevant documents to retrieve. Default value is 5.\n",
                "\n",
                "    Returns:\n",
                "        List[int]: A list of indices corresponding to the top k most relevant documents in the corpus.\n",
                "    \"\"\"\n",
                "\n",
                "    # Generate the embedding for the query using the pre-trained model.\n",
                "    # The model.encode() method typically returns a 1D array for a single string,\n",
                "    # but cosine_similarity expects 2D arrays (e.g., (1, embedding_dim) for a single query).\n",
                "    query_embedding = model.encode([query]).reshape(1, -1)\n",
                "\n",
                "    # Calculate the cosine similarity scores between the query embedding and the pre-computed document embeddings.\n",
                "    # cosine_similarity returns a 2D array; we take the first (and only) row [0] to get a 1D array of scores.\n",
                "    similarity_scores = cosine_similarity(query_embedding, document_embeddings)[0]\n",
                "\n",
                "    # Sort the similarity scores in descending order and get the indices.\n",
                "    # np.argsort returns the indices that would sort an array. [::-1] reverses this order\n",
                "    # to get indices for descending sort.\n",
                "    similarity_indices = np.argsort(similarity_scores)[::-1]\n",
                "\n",
                "    # Select the indices of the top k documents as a numpy array.\n",
                "    top_k_indices_array = similarity_indices[:top_k]\n",
                "\n",
                "    # Cast them to int\n",
                "    top_k_indices = [int(x) for x in top_k_indices_array]\n",
                "\n",
                "    return top_k_indices\n",
                "\n",
                "# Test the function\n",
                "print(semantic_search_retrieve(\"What are the recent news about GDP?\"))"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 3.5 RRF Retrieve\n",
                "\n",
                "Reciprocal Rank Fusion (RRF) is an information retrieval technique used to combine results from multiple ranking systems."
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Exercise 3: Reciprocal Rank Fusion Function"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "def reciprocal_rank_fusion(list1, list2, top_k=5, K=60):\n",
                "    \"\"\"\n",
                "    Fuse rank from multiple IR systems using Reciprocal Rank Fusion.\n",
                "\n",
                "    Args:\n",
                "        list1 (list[int]): A list of indices of the top-k documents that match the query.\n",
                "        list2 (list[int]): Another list of indices of the top-k documents that match the query.\n",
                "        top_k (int): The number of top documents to consider from each list for fusion. Defaults to 5.\n",
                "        K (int): A constant used in the RRF formula. Defaults to 60.\n",
                "\n",
                "    Returns:\n",
                "        list[int]: A list of indices of the top-k documents sorted by their RRF scores.\n",
                "    \"\"\"\n",
                "\n",
                "    # Create a dictionary to store the RRF scores for each document index\n",
                "    rrf_scores = {}\n",
                "\n",
                "    # Iterate over each document list\n",
                "    for lst in [list1, list2]:\n",
                "        # Calculate the RRF score for each document index\n",
                "        for rank, item in enumerate(lst, start=1): # Start = 1 set the first element as 1 and not 0. \n",
                "                                                   # This is a convention on how ranks work (the first element in ranking is denoted by 1 and not 0 as in lists)\n",
                "            # If the item is not in the dictionary, initialize its score to 0\n",
                "            if item not in rrf_scores:\n",
                "                rrf_scores[item] = 0\n",
                "            # Update the RRF score for each document index using the formula 1 / (rank + K)\n",
                "            rrf_scores[item] += 1 / (rank + K)\n",
                "\n",
                "    # Sort the document indices based on their RRF scores in descending order\n",
                "    sorted_items = sorted(rrf_scores.keys(), key=rrf_scores.get, reverse=True)\n",
                "\n",
                "    # Slice the list to get the top-k document indices\n",
                "    top_k_indices = [int(x) for x in sorted_items[:top_k]]\n",
                "\n",
                "    return top_k_indices\n",
                "\n",
                "# Test the function\n",
                "list1 = semantic_search_retrieve('What are the recent news about GDP?')\n",
                "list2 = bm25_retrieve('What are the recent news about GDP?')\n",
                "rrf_list = reciprocal_rank_fusion(list1, list2)\n",
                "print(f\"Semantic Search List: {list1}\")\n",
                "print(f\"BM25 List: {list2}\")\n",
                "print(f\"RRF List: {rrf_list}\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 4 - Completing the RAG System\n",
                "\n",
                "### 4.1 Creating the final prompt"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "def generate_final_prompt(query, top_k, retrieve_function = None, use_rag=True):\n",
                "    \"\"\"\n",
                "    Generates an augmented prompt for a Retrieval-Augmented Generation (RAG) system by retrieving the top_k most \n",
                "    relevant documents based on a given query.\n",
                "\n",
                "    Parameters:\n",
                "    query (str): The search query for which the relevant documents are to be retrieved.\n",
                "    top_k (int): The number of top relevant documents to retrieve.\n",
                "    retrieve_function (callable): The function used to retrieve relevant documents. If 'reciprocal_rank_fusion', \n",
                "                                  it will combine results from different retrieval functions.\n",
                "    use_rag (bool): A flag to determine whether to incorporate retrieved data into the prompt (default is True).\n",
                "\n",
                "    Returns:\n",
                "    str: A prompt that includes the top_k relevant documents formatted for use in a RAG system.\n",
                "    \"\"\"\n",
                "\n",
                "    # Define the prompt as the initial query\n",
                "    prompt = query\n",
                "    \n",
                "    # If not using rag, return the prompt\n",
                "    if not use_rag:\n",
                "        return prompt\n",
                "\n",
                "\n",
                "    # Determine which retrieve function to use based on its name.\n",
                "    if retrieve_function.__name__ == 'reciprocal_rank_fusion':\n",
                "        # Retrieve top documents using two different methods.\n",
                "        list1 = semantic_search_retrieve(query, top_k)\n",
                "        list2 = bm25_retrieve(query, top_k)\n",
                "        # Combine the results using reciprocal rank fusion.\n",
                "        top_k_indices = retrieve_function(list1, list2, top_k)\n",
                "    else:\n",
                "        # Use the provided retrieval function.\n",
                "        top_k_indices = retrieve_function(query=query, top_k=top_k)\n",
                "    \n",
                "    \n",
                "    # Retrieve documents from the dataset using the indices.\n",
                "    relevant_documents = query_news(top_k_indices)\n",
                "    \n",
                "    formatted_documents = []\n",
                "\n",
                "    # Iterate over each retrieved document.\n",
                "    for document in relevant_documents:\n",
                "        # Format each document into a structured string.\n",
                "        formatted_document = (\n",
                "            f\"Title: {document['title']}, Description: {document['description']}, \"\n",
                "            f\"Published at: {document['published_at']}\\nURL: {document['url']}\"\n",
                "        )\n",
                "        # Append the formatted string to the main data string with a newline for separation.\n",
                "        formatted_documents.append(formatted_document)\n",
                "\n",
                "    retrieve_data_formatted = \"\\n\".join(formatted_documents)\n",
                "    \n",
                "    prompt = (\n",
                "        f\"Answer the user query below. There will be provided additional information for you to compose your answer. \"\n",
                "        f\"The relevant information provided is from 2024 and it should be added as your overall knowledge to answer the query, \"\n",
                "        f\"you should not rely only on this information to answer the query, but add it to your overall knowledge.\"\n",
                "        f\"Query: {query}\\n\"\n",
                "        f\"2024 News: {retrieve_data_formatted}\"\n",
                "    )\n",
                "   \n",
                "    return prompt\n",
                "\n",
                "def llm_call(query, retrieve_function = None, top_k = 5,use_rag = True):\n",
                "\n",
                "    # Get the system and user dictionaries\n",
                "    prompt = generate_final_prompt(query, top_k = top_k, retrieve_function = retrieve_function, use_rag = use_rag)\n",
                "\n",
                "    generated_response = generate_with_single_input(prompt)\n",
                "\n",
                "    generated_message = generated_response['content']\n",
                "    \n",
                "    return generated_message\n",
                "\n",
                "# Test the function\n",
                "query = \"Recent news in technology. Provide sources.\"\n",
                "print(llm_call(query, retrieve_function = semantic_search_retrieve))"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 4.2 Experimenting with the RAG system"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Test the widget with different queries\n",
                "display_widget(llm_call, semantic_search_retrieve, bm25_retrieve, reciprocal_rank_fusion)"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 4.3 Analysis and Comparison\n",
                "\n",
                "Let's test different queries to compare the performance of each method:"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Test queries\n",
                "test_queries = [\n",
                "    \"What were the most important events of the past year?\",\n",
                "    \"How is global warming progressing in 2024?\",\n",
                "    \"Tell me about the most recent advances in AI.\",\n",
                "    \"Give me the most important facts from past year.\"\n",
                "]\n",
                "\n",
                "for query in test_queries:\n",
                "    print(f\"\\n{'='*60}\")\n",
                "    print(f\"Query: {query}\")\n",
                "    print(f\"{'='*60}\")\n",
                "    \n",
                "    print(\"\\n1. RAG with Semantic Search:\")\n",
                "    print(llm_call(query, retrieve_function=semantic_search_retrieve))\n",
                "    \n",
                "    print(\"\\n2. RAG with BM25:\")\n",
                "    print(llm_call(query, retrieve_function=bm25_retrieve))\n",
                "    \n",
                "    print(\"\\n3. RAG with Reciprocal Rank Fusion:\")\n",
                "    print(llm_call(query, retrieve_function=reciprocal_rank_fusion))\n",
                "    \n",
                "    print(\"\\n4. Without RAG:\")\n",
                "    print(llm_call(query, use_rag=False))\n",
                "    \n",
                "    print(\"\\n\" + \"-\"*60 + \"\\n\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## Summary and Analysis\n",
                "\n",
                "### Key Findings:\n",
                "\n",
                "1. **BM25 Retrieve**: Good for keyword-based queries and exact matches\n",
                "2. **Semantic Search**: Better for understanding context and meaning\n",
                "3. **Reciprocal Rank Fusion**: Combines the strengths of both methods\n",
                "4. **Without RAG**: Provides general knowledge but may lack specific, recent information\n",
                "\n",
                "### Performance Comparison:\n",
                "\n",
                "- **Semantic Search** tends to perform better for complex, contextual queries\n",
                "- **BM25** excels at keyword matching and specific term searches\n",
                "- **RRF** provides a balanced approach by combining both methods\n",
                "- **No RAG** gives general responses but may miss recent, specific information\n",
                "\n",
                "### Best Use Cases:\n",
                "\n",
                "- Use **Semantic Search** for queries requiring understanding of context and meaning\n",
                "- Use **BM25** for queries with specific keywords or terms\n",
                "- Use **RRF** for general queries where you want the best of both worlds\n",
                "- Use **No RAG** when you want general knowledge without specific recent information"
            ]
        }
    ],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "codemirror_mode": {
                "name": "ipython",
                "version": 3
            },
            "file_extension": ".py",
            "mimetype": "text/x-python",
            "name": "python",
            "nbconvert_exporter": "python",
            "pygments_lexer": "ipython3",
            "version": "3.8.5"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 4
}

# Write the notebook to file
with open('RAG_Assignment_2_Solutions.ipynb', 'w') as f:
    json.dump(notebook, f, indent=2)

print("✅ Jupyter notebook created successfully!")
print("📁 File location: RAG_Assignment_2_Solutions.ipynb")
print("🚀 You can now open it with: jupyter lab RAG_Assignment_2_Solutions.ipynb") 