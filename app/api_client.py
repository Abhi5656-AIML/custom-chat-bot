import os
from logger import CustomLogger
import groq

class GroqClient:
    def __init__(self):
        self.api_client=os.getenv('API_KEY')
        self.client=groq.Client(api_key=self.api_client)
        self.logger=CustomLogger().get_logger()

    def get_response(self,messages):
        """ send the messages and reveivce response from apis"""
        try:
            self.logger.info("Sending the messages")
            chat_completion = self.client.chat.completions.create(
                messages=messages,
                model="llama-3.1-8b-instant"  
            )
            response = chat_completion.choices[0].message.content
            self.logger.info("Received response from Groq API.")
            return response
        except Exception as e:
            self.logger.error(f"Error communicating with Groq API: {e}")
            return "Sorry, I couldn't get a response at this time."
        
    def get_embedding(self, text):
        """
        Generate an embedding for a given text using Groq's embedding model.
        """
        embedding_response = self.client.embeddings.create(
            input=[text],
            # Use the recommended model for embeddings
            model="nomic-embed-text"
        )
        # The API returns a list of embeddings; we return the first one.
        return embedding_response.data[0].embedding