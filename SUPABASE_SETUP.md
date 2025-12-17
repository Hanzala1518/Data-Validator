# Supabase Setup Guide

## Step 1: Create a Supabase Project

1. Go to [https://supabase.com](https://supabase.com)
2. Sign up or log in to your account
3. Click **"New Project"**
4. Fill in the details:
   - **Name**: Provider Data Validator (or your preferred name)
   - **Database Password**: Choose a strong password (SAVE THIS!)
   - **Region**: Choose the closest region to your location
   - **Pricing Plan**: Free tier is sufficient for development

5. Click **"Create new project"** and wait for provisioning (1-2 minutes)

## Step 2: Get Database Connection String

1. Once your project is ready, go to **Settings** (gear icon in sidebar)
2. Click on **Database** in the settings menu
3. Scroll down to **Connection string** section
4. Find the **"URI"** tab
5. Copy the connection string - it looks like:
   ```
   postgresql://postgres:[YOUR-PASSWORD]@db.[PROJECT-REF].supabase.co:5432/postgres
   ```

## Step 3: Configure Environment Variables

1. Open the `.env` file in the project root
2. Replace `[YOUR-PASSWORD]` with your database password
3. Replace `[YOUR-PROJECT-REF]` with your project reference (from the connection string)

Example:
```env
DATABASE_URL=postgresql://postgres:MyStr0ngP@ssw0rd@db.abcdefghijklmnop.supabase.co:5432/postgres
```

## Step 4: Initialize Database Schema

Run the setup script to create all required tables:

```powershell
python scripts/setup_database.py
```

You should see output like:
```
Setting up database schema...
Database connection successful
Executed: CREATE EXTENSION IF NOT EXISTS "uuid-ossp"...
Executed: CREATE TABLE IF NOT EXISTS jobs...
...
Database schema created successfully!
```

## Step 5: Verify in Supabase Dashboard

1. Go back to your Supabase project dashboard
2. Click on **Table Editor** in the sidebar
3. You should see these tables:
   - `jobs`
   - `providers`
   - `validation_fields`
   - `documents`

## Step 6: (Optional) Enable Row Level Security

For production deployments, consider enabling RLS:

1. In Supabase Dashboard, go to **Authentication** > **Policies**
2. Enable RLS on tables as needed
3. Create policies based on your security requirements

## Supabase Features You Can Use

- **Database Backups**: Automatic daily backups (Pro plan)
- **Dashboard**: View and edit data directly
- **SQL Editor**: Run custom queries
- **API**: Auto-generated REST and GraphQL APIs (if needed)
- **Monitoring**: View database performance metrics

## Connection Pooling (Production)

For production, use connection pooling:

1. In Supabase Dashboard > Settings > Database
2. Find **Connection Pooling** section
3. Use the **Transaction** mode connection string
4. Update DATABASE_URL in your `.env` file

Transaction mode connection string format:
```
postgresql://postgres:[PASSWORD]@db.[PROJECT-REF].supabase.co:6543/postgres?pgbouncer=true
```

## Troubleshooting

**Connection timeout:**
- Check if your IP is allowed in Database Settings > Network Restrictions
- By default, Supabase allows all IPs (0.0.0.0/0)

**SSL/TLS errors:**
- Supabase requires SSL by default
- The connection string includes SSL configuration automatically

**Too many connections:**
- Supabase Free tier: 60 concurrent connections
- Use connection pooling for production
- Close connections properly in your code

**Password issues:**
- If you forgot your password, reset it in Settings > Database > Database password

## Next Steps

After database setup:
1. Generate demo data: `python scripts/seed_demo_data.py`
2. Start backend: `uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload`
3. Start frontend: `streamlit run frontend/app.py --server.port 5000`

## Security Best Practices

1. **Never commit `.env` to git** - it's already in `.gitignore`
2. **Use different projects** for development and production
3. **Rotate database password** periodically
4. **Enable RLS** before going to production
5. **Use connection pooling** in production
6. **Monitor your usage** in the Supabase dashboard
