from supabase import create_client, Client

SUPABASE_URL='https://xoxkbvfqkkxahzselkns.supabase.co'
SUPABASE_KEY='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InhveGtidmZxa2t4YWh6c2Vsa25zIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc2MzIxNDY0MywiZXhwIjoyMDc4NzkwNjQzfQ.3i9OQhgRvKEnfgkeP2_Ry1zXUogIX3zuj1dNl0N9ENY'
 
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

results = supabase.table('usuarios').select('*').execute()
print(results.data)
