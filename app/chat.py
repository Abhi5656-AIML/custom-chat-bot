

from app.api_client import GroqClient
import chromadb
import uuid

from chromadb.utils import embedding_functions


class ChatManager:
    """Class to manage personalized chat interactions with memory."""

    def __init__(self, user_id):
        self.client = GroqClient() 
        self.user_id = user_id
        self.conversation_history = []  
        self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        
        # Initialize ChromaDB
        self.chroma_client = chromadb.EphemeralClient()
        self.collection = self.chroma_client.get_or_create_collection(
            name=f"user_{self.user_id}_chat_history",
            embedding_function=self.embedding_function # Pass the new function here
        )

    def add_message(self, role, content):
        """Add a message to conversation and ChromaDB memory."""
        self.conversation_history.append({"role": role, "content": content})
        self.collection.add(
            documents=[content],
            metadatas=[{"role": role}],
            ids=[str(uuid.uuid4())]
        )

    def retrieve_relevant_messages(self, query, k=3):
        """Retrieve top-k relevant past messages as context."""
        if self.collection.count() == 0:
            return ""
            
        results = self.collection.query(
            query_texts=[query],
            n_results=k
        )

        context = ""
        if results and results['documents']:
            for doc, metadata in zip(results['documents'][0], results['metadatas'][0]):
                context += f"{metadata['role']}: {doc}\n"
        return context

    # In your ChatManager class in app/chat.py

    def get_response(self, user_message):
        """
        Generate AI response with memory context and return it.
        This version uses a structured "meta-prompt" for better conversational awareness.
        """
        
        GENERIC_MESSAGES = [
            "hello", "hi", "hey", "hello again", "thanks", 
            "thank you", "ok", "okay", "bye", "goodbye"
        ]

        context = ""
        if user_message.lower().strip() not in GENERIC_MESSAGES:
            context = self.retrieve_relevant_messages(user_message)

        self.add_message("user", user_message)
        
        if context:
            prompt = f"""You are a helpful assistant with a memory of the previous conversation.
Use the provided "Conversation History" to answer the user's "Current Question".
Your task is to be aware of what was discussed before.

[Conversation History]
{context}
[/Conversation History]

[Current Question]
{user_message}
[/Current Question]

Answer the Current Question based on the Conversation History:"""
        else:
            # If there's no context (e.g., first message or a generic greeting), use a simpler prompt.
            prompt = f"""You are a helpful assistant. Please respond to the user's message.
User's message: {user_message}"""

        messages = [{"role": "user", "content": prompt}]
        
        ai_response = self.client.get_response(messages)
        self.add_message("assistant", ai_response)

        return ai_response