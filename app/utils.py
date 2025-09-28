import logging,re

def log_error(message):
    logger=logging.getLogger(__name__)
    logging.error(message)

def format_message(response):#this fuction is to bring markdown language to html language
    response=response.replace('\n','<br>')
    response=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1<strong>',response)
    response=re.sub(r'\*(.*?)\*',r'<em>\1<em>',response)
    response = re.sub(r'(?m)^(#+)\s*(.*)', lambda m: f'<h{len(m.group(1))}>{m.group(2)}</h{len(m.group(1))}>', response)
    response = re.sub(r'(?m)^\d+\.\s*(.*)', r'<li>\1</li>', response)
    response = re.sub(r'(?m)^\-\s*(.*)', r'<li>\1</li>', response)
    if '<li>' in response:
        response = '<ul>' + response + '</ul>'
    if "```" in response:
        parts = response.split("```")
        formatted_response = ""
        for i, part in enumerate(parts):
            if i % 2 == 1:  # Odd index means it's code
                formatted_response += f'<pre class="code-block"><code>{part}</code></pre>'
            else:
                formatted_response += part.replace('\n', '<br>')  # Replace newlines with <br>
        return formatted_response

    return response
