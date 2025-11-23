"""Knowledge Base articles for RAG system."""

KB_ARTICLES = {
    "article_1": {
        "id": "article_1",
        "title": "How to Configure Automations in Hiver",
        "content": """Automations in Hiver allow you to automatically perform actions on emails based on conditions.

Step-by-step guide:
1. Navigate to Settings > Automations
2. Click 'Create New Automation'
3. Set conditions:
   - Subject contains specific keywords
   - From specific senders
   - Has certain tags
4. Choose actions:
   - Auto-assign to team member
   - Apply tag
   - Mark as spam
   - Move to folder
5. Set priority (higher = runs first)
6. Click 'Test' to verify
7. Click 'Save' to enable

Common use cases:
- Auto-assign billing inquiries to finance team
- Tag customer refund requests
- Auto-close automated replies

Troubleshooting:
- If automation not triggering: Check rule conditions match email content
- If creating duplicates: Check for overlapping automation rules
- If slow: Reduce number of conditions or simplify actions""",
        "tags": ["automation", "setup", "workflow", "configuration"]
    },
    
    "article_2": {
        "id": "article_2",
        "title": "CSAT Configuration and Analytics",
        "content": """CSAT (Customer Satisfaction) scores help measure customer satisfaction with your support.

Enable CSAT:
1. Go to Analytics > CSAT
2. Click 'Enable CSAT'
3. Configure survey questions
4. Set when surveys are sent (after resolution recommended)
5. Set reminder frequency

CSAT Scores:
- 5 stars: Very satisfied
- 4 stars: Satisfied
- 3 stars: Neutral
- 2 stars: Dissatisfied
- 1 star: Very dissatisfied

View CSAT reports:
1. Go to Analytics > Reports
2. Select 'CSAT' from dropdown
3. Choose date range
4. Filter by agent, customer, or tag

Requirements:
- CSAT requires customers to respond to survey
- Survey only sent for resolved conversations
- Requires CSAT module to be enabled

Note: CSAT scores appear in dashboard only after surveys are sent and customers respond.""",
        "tags": ["analytics", "csat", "customer_satisfaction", "reports"]
    },
    
    "article_3": {
        "id": "article_3",
        "title": "Troubleshooting Missing Analytics Data",
        "content": """If analytics data like CSAT scores are missing or not displaying, follow these steps:

Step 1: Check if analytics module is enabled
- Go to Admin > Modules
- Verify 'Analytics' is enabled
- If not, click Enable

Step 2: Verify conversations are marked resolved
- Analytics only counts resolved conversations
- Go to Inbox, check if conversations have green 'Resolved' status
- Manually mark unresolved conversations as resolved

Step 3: Check CSAT is enabled and surveys sent
- Go to Analytics > CSAT
- Verify CSAT is enabled
- Check if surveys were actually sent to customers
- Surveys won't show if no customer has responded yet

Step 4: Check dashboard filters
- Dashboard may have filters applied
- Click Filters button
- Verify date range is correct
- Clear any customer or agent filters

Step 5: Wait for data sync
- Analytics data updates every 15 minutes
- Wait 15-30 minutes for data to appear
- Refresh page with Ctrl+R

Common issues:
- CSAT appears missing when conversations aren't resolved
- Data only shows if it falls within dashboard date range
- Some metrics require minimum volume of data

If still missing:
- Contact support with screenshot and timestamp
- Check system status page for outages""",
        "tags": ["troubleshooting", "analytics", "csat", "missing_data"]
    },
    
    "article_4": {
        "id": "article_4",
        "title": "Admin Panel and User Management",
        "content": """Manage team members and permissions in the Admin Panel.

Add new user:
1. Go to Admin > Users
2. Click 'Add User'
3. Enter email address
4. Select role:
   - Admin: Full access
   - Supervisor: View all, limited management
   - Agent: Only assigned conversations
5. Assign to team/department
6. Set permissions
7. Click 'Send Invite'

User roles and permissions:
- Admin: Can manage users, settings, billing
- Supervisor: Can view all conversations, assign users
- Agent: Can only view assigned conversations

Fix "Authorization Missing" error:
- This error appears when user doesn't have permission
- Ensure your account has Admin role
- Try logging out and logging in again
- Check if account was suspended

Manage permissions:
1. Go to Admin > Roles
2. Select role to edit
3. Check/uncheck permissions
4. Click 'Save'

Remove user:
1. Go to Admin > Users
2. Find user
3. Click three-dot menu
4. Click 'Remove'
5. Confirm removal

Note: Removed users lose access to Hiver but conversations remain.""",
        "tags": ["admin", "user_management", "permissions", "authorization"]
    },
    
    "article_5": {
        "id": "article_5",
        "title": "Knowledge Base Setup and Smart Suggestions",
        "content": """Hiver Copilot can suggest relevant KB articles to agents using Smart Suggestions.

Create KB articles:
1. Go to Admin > Knowledge Base
2. Click 'Create Article'
3. Enter title (clear, descriptive)
4. Write content (use headers, lists, code blocks)
5. Add tags for easy searching
6. Set category (Optional, Support, Troubleshooting, etc.)
7. Click 'Publish'

Organize with tags:
- Tags help categorize articles
- Smart Suggestions uses tags for matching
- Example tags: billing, login, password, refund, feature

Enable Smart Suggestions:
1. Go to Admin > Copilot
2. Toggle 'Smart Suggestions' ON
3. Set suggestion threshold (0.5-1.0)
4. Click 'Save'

How Smart Suggestions work:
- Agent types reply to customer
- System analyzes email content
- Searches KB for matching articles
- Suggests top 2-3 most relevant articles
- Agent can click to insert article content

Improve suggestion quality:
- Use specific titles (not just 'FAQ')
- Add detailed tags
- Keep articles focused on single topic
- Use clear language
- Include troubleshooting steps

View suggestion analytics:
- Go to Analytics > Copilot
- See which articles agents use
- See which suggestions are clicked
- Use data to improve KB quality

Troubleshooting:
- If suggestions irrelevant: Check article tags
- If no suggestions appear: Verify Smart Suggestions enabled
- If suggestions are slow: Reduce number of articles or simplify content""",
        "tags": ["knowledge_base", "copilot", "smart_suggestions", "setup"]
    }
}