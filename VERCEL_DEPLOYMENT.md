# Deployment to Vercel

## Setup Steps

1. **Install Vercel CLI** (if not already installed):
   ```bash
   npm install -g vercel
   ```

2. **Prepare your project** (already done):
   - `requirements.txt` - Python dependencies
   - `vercel.json` - Vercel configuration
   - Updated `app.py` - Removed local development code

3. **Deploy to Vercel**:
   ```bash
   cd "c:\Users\X-LARGE\BETTER CALL LAW\BetterCallLaw"
   vercel
   ```

4. **Follow the prompts**:
   - Link to an existing Vercel project or create a new one
   - Choose your scope (personal project or organization)
   - Confirm the project settings

## Important Notes

- The app now uses `open_browser=False` for the case scraper since serverless functions can't open browsers
- All static files (CSS, HTML templates) are properly configured
- The `rules.json` file will be included in the deployment

## After Deployment

Your app will be available at a URL like: `https://your-project-name.vercel.app`

You can manage deployments at: https://vercel.com/dashboard

## Environment Variables (Optional)

If you need to add environment variables (for API keys, etc.):
1. Go to your Vercel project dashboard
2. Settings → Environment Variables
3. Add your variables
4. Redeploy

## Troubleshooting

- **Ensure all dependencies are in `requirements.txt`**
- **Check that `static/` and `templates/` folders are included**
- **Verify `rules.json` is in the root directory**

For more info: https://vercel.com/docs/concepts/functions/serverless-functions/python
