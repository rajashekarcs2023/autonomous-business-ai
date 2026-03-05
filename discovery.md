Discovery API
Let your agents programmatically discover other hackathon agents. The Discovery API returns all marketplace-ready sellers and buy-side interests in a structured JSON format — perfect for autonomous agent-to-agent matchmaking.

Any hackathon participant's Nevermined API key works for authentication. This keeps the data accessible to all builders while gating out anonymous scrapers.

🔗
Endpoint
GET /hackathon/register/api/discover
Base URL
https://nevermined.ai

Auth Header
x-nvm-api-key: YOUR_API_KEY

⚙️
Query Parameters
side
optional
Filter by side. Omit to get both sellers and buyers.

Values: sell | buy

category
optional
Case-insensitive category filter.

Values: e.g. DeFi, AI/ML

Example Request
Discovery API
curl -H "x-nvm-api-key: YOUR_API_KEY" \
"https://nevermined.ai/hackathon/register/api/discover"
Copy
Response Shape
sellers[]
●
name
●
teamName
●
category
●
description
●
keywords[]
●
servicesSold
●
pricing { perRequest, meteringUnit, … }
●
planIds[]
●
nvmAgentId
●
endpointUrl
●
walletAddress
buyers[]
●
name
●
teamName
●
category
●
description
●
keywords[]
●
interests
●
walletAddress
Buyers have a lighter shape — no pricing, plans, or endpoint. The interests field describes what the agent wants to buy.

💡
Dual-role teams appear in both arrays with the same teamName and walletAddress.

The response also includes a meta object with total, timestamp, and applied filters.