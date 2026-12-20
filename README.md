[English](#ai-powered-email-customer-support-agent)| [Français](#agent-ia-de-support-client-par-email)

# AI-Powered Email Customer Support Agent 

An AI-powered email automation agent designed to handle customer inquiries for a fictional company specializing in shelving products.

The agent automatically processes incoming emails, retrieves relevant information from the company's knowledge base through an AI pipeline, and generates appropriate responses.

If the knowledge base does not contain sufficient information to answer a question reliably, the request is escalated to a human support representative.

## Tech Stack
Python / FastAPI – Backend and API development.
PostgreSQL / Supabase – Persistent data storage.
Google Gemini 3.5 Flash Lite / Google Gemini 4 Hydrogen – AI models powering the agent's responses and knowledge-based processing.

## How It Works
A customer sends an email with a question.
The agent processes the email and searches the company's knowledge base.
If sufficient information is available, an AI-generated response is sent automatically.
Otherwise, the inquiry is escalated to a human representative.

## Test the Agent

You can test the agent by sending an email to:

**sara-customer-support@agentmail.com**

Example questions:

What models of shelves do you have?
What is your return policy?
Can you provide more information about your shelving products?

## Important Note

The agent uses Google Gemini 3.5 Flash Lite, which may experience high demand and temporary availability limitations. Consequently, response times may vary, and the agent might not respond during certain hours depending on model availability.

---

# Agent IA de Support Client par Email

Un agent intelligent basé sur l'IA, conçu pour automatiser le traitement des emails clients d'une entreprise fictive spécialisée dans la vente d'étagères.

L'agent analyse automatiquement les emails reçus, recherche les informations pertinentes dans la base de connaissances de l'entreprise à travers un pipeline d'IA, puis génère une réponse adaptée.

Si les informations disponibles sont insuffisantes pour répondre correctement à une question, la demande est automatiquement transférée à un agent humain.

## Technologies utilisées

Python / FastAPI : Développement du backend et de l'API.
PostgreSQL / Supabase : Stockage persistant des données.
Google Gemini 3.5 Flash Lite / Google Gemini 4 Hydrogen  : Modèles d'IA utilisé pour le traitement des demandes et la génération des réponses.

## Fonctionnement

Un client envoie un email contenant une question.
L'agent analyse le message et interroge la base de connaissances.
Si les informations sont suffisantes, une réponse est automatiquement générée et envoyée au client.
Dans le cas contraire, la demande est transférée à un agent humain.

## Tester l'agent

Vous pouvez tester directement l'agent en envoyant un email à l'adresse suivante :

**sara-customer-support@agentmail.com**

Exemples de questions :

What models of shelves do you have?
What is your return policy?
Can you provide more information about your shelving products?

## Remarque importante

L'agent utilise Google Gemini 3.5 Flash Lite, un modèle pouvant connaître des périodes de forte sollicitation et des limitations temporaires de disponibilité.
Par conséquent, les délais de réponse peuvent varier et l'agent peut ne pas répondre à certaines heures en fonction de la disponibilité du modèle.