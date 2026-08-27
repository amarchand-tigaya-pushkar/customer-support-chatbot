# AI-Powered Customer Support Chatbot Using Rasa and NLP with Python

## Project Overview

This project is an **AI-powered customer support chatbot** built using
**Rasa, Natural Language Processing (NLP), and Python**.

The chatbot is designed to understand common customer queries and
provide automated responses for:

-   Product information
-   Order status
-   Refund policy
-   Delivery time
-   Complaint registration
-   Customer support contact
-   Greetings and goodbye

The project demonstrates how NLP-based intent classification, Rasa
rules, stories, and responses can be combined to build a practical
customer-support assistant.

## Project Title

**AI-Powered Customer Support Chatbot Using Rasa and NLP with Python**

## Objective

The main objective is to create a chatbot that can understand customer
questions and automatically provide relevant support responses.

Example:

``` text
User: I want to track my order
Bot: Your order is being processed.
```

## Technologies Used

-   Python 3.10
-   Rasa 3.6.21
-   Rasa SDK 3.6.2
-   Natural Language Processing (NLP)
-   YAML
-   TensorFlow
-   Scikit-learn

## Features

### 1. Product Information

Answers basic questions about products and available product
information.

### 2. Order Status

Handles customer requests to track an order.

Example:

``` text
User: I want to track my order
Bot: Your order is being processed.
```

### 3. Delivery Information

Provides an estimated delivery time.

Example:

``` text
User: How long will delivery take?
Bot: Delivery usually takes 3-5 business days.
```

### 4. Refund Policy

Provides information about the refund process.

Example:

``` text
User: I want a refund
Bot: You can request a refund within 7 days of receiving your order.
```

### 5. Complaint Handling

Allows users to communicate that they have a complaint or issue.

### 6. Customer Support

Provides information about contacting customer support.

### 7. Greeting and Goodbye

Handles common greetings and conversation-ending messages.

## Rasa Project Structure

``` text
project-18--customer_support_chatbot/
│
├── actions/
│   └── actions.py
│
├── data/
│   ├── nlu.yml
│   ├── stories.yml
│   └── rules.yml
│
├── config.yml
├── domain.yml
├── endpoints.yml
├── credentials.yml
├── requirements.txt
├── README.md
└── .gitignore
```

## Important Rasa Files

### `data/nlu.yml`

Contains training examples used by Rasa to understand different user
intents.

Examples include:

-   `greet`
-   `goodbye`
-   `product_info`
-   `delivery_time`
-   `refund_policy`
-   `complaint`
-   `contact_support`
-   `check_order_status`

### `domain.yml`

Defines the chatbot's intents and responses.

### `data/rules.yml`

Defines fixed conversation rules and maps intents to appropriate
responses.

### `data/stories.yml`

Defines example conversation flows used by Rasa's dialogue management
system.

### `config.yml`

Configures the NLP pipeline and dialogue policies used by Rasa.

### `actions/actions.py`

Contains Python custom-action code that can be extended later for
database/API-based operations such as real-time order tracking.

## NLP Workflow

``` text
User Message
     ↓
Tokenization
     ↓
Feature Extraction
     ↓
Intent Detection
     ↓
Rule / Story Matching
     ↓
Bot Response
```

## Installation

### 1. Create and open the project folder

``` powershell
cd project-18--customer_support_chatbot
```

### 2. Create a Python virtual environment

``` powershell
py -3.10 -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

``` powershell
venv\Scripts\activate
```

### 4. Install dependencies

``` powershell
python -m pip install -r requirements.txt
```

## Validate the Rasa Project

``` powershell
rasa data validate
```

## Train the Chatbot

``` powershell
rasa train
```

The trained Rasa model is generated in the `models/` directory.

## Run the Chatbot

``` powershell
rasa shell
```

## Sample Conversation

``` text
Your input -> hello
Hey! How are you?

Your input -> I want to track my order
Your order is being processed.

Your input -> I want a refund
You can request a refund within 7 days of receiving your order.

Your input -> How long will delivery take
Delivery usually takes 3-5 business days.

Your input -> Tell me about the product
Sure! Please tell me which product you want information about.

Your input -> I have a complaint
I'm sorry you had an issue. Please tell me what went wrong.

Your input -> I want to contact customer support
You can contact our customer support team for further assistance.

Your input -> bye
Bye! Have a great day.
```

## Future Improvements

This project can be extended into a production-ready customer support
system by adding:

-   Real-time order tracking through an API or database
-   Product database integration
-   Customer authentication
-   Ticket creation and complaint tracking
-   WhatsApp or web-chat integration
-   REST API integration
-   Database-backed conversation history
-   Human-agent handoff
-   Multilingual support
-   Web-based chatbot interface

## Learning Outcomes

Through this project, the following concepts are demonstrated:

-   NLP and intent classification
-   Rasa NLU
-   Rasa dialogue management
-   Training data preparation
-   YAML configuration
-   Rules and stories
-   Python virtual environments
-   Rasa model training and testing
-   Building an AI-based customer support workflow

## Author

**Moto**

Data Science & AI Project Portfolio

## Project Type

**Artificial Intelligence \| Natural Language Processing \| Chatbot \|
Rasa \| Python**
