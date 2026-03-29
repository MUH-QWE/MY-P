import { execSync, spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT_DIR = __dirname;
const WEB_DIR = path.join(ROOT_DIR, 'web-version');

async function run() {
  console.log('🚀 Finalizing Security Scanner Setup...');

  // 1. Ensure .env exists
  const envPath = path.join(WEB_DIR, '.env');
  if (!fs.existsSync(envPath)) {
    console.log('📝 Creating default .env file...');
    fs.writeFileSync(envPath, 'DATABASE_URL="file:./db/custom.db"\n');
  }

  // 2. Ensure db directory exists
  const dbDir = path.join(WEB_DIR, 'db');
  if (!fs.existsSync(dbDir)) {
    console.log('📂 Creating database directory...');
    fs.mkdirSync(dbDir, { recursive: true });
  }

  // 3. Ensure reports directory exists
  const reportsDir = path.join(WEB_DIR, 'reports');
  if (!fs.existsSync(reportsDir)) {
    console.log('📂 Creating reports directory...');
    fs.mkdirSync(reportsDir, { recursive: true });
  }

  // 4. Install dependencies if node_modules is missing
  if (!fs.existsSync(path.join(ROOT_DIR, 'node_modules'))) {
    console.log('📦 Installing dependencies (all workspaces)...');
    try {
      execSync('npm install', { cwd: ROOT_DIR, stdio: 'inherit' });
    } catch (e) {
      console.error('❌ Failed to install dependencies. Make sure npm is installed.');
      process.exit(1);
    }
  }

  // 5. Prisma Sync
  console.log('🔄 Syncing database schema...');
  try {
    execSync('npx prisma generate', { cwd: WEB_DIR, stdio: 'inherit' });
    execSync('npx prisma db push --accept-data-loss', { cwd: WEB_DIR, stdio: 'inherit' });
  } catch (e) {
    console.error('❌ Prisma sync failed.');
    process.exit(1);
  }

  // 6. Check for Port 3000
  console.log('🌐 Checking port 3000...');
  // Logic to kill port 3000 depends on OS, but we'll try a generic approach or let Next.js handle it
  // (The .bat usually handles this, but we'll try here too)

  // 7. Start the app
  console.log('✨ Starting the Security Scanner...');
  
  return new Promise((resolve, reject) => {
    const child = spawn('npm', ['run', 'dev'], {
      cwd: WEB_DIR,
      stdio: 'inherit',
      shell: true
    });

    child.on('close', (code) => {
      if (code !== 0) {
        console.error(`❌ System exited with code ${code}`);
        reject(new Error(`Exit code ${code}`));
      } else {
        console.log(`✅ System exited normally.`);
        resolve();
      }
    });

    child.on('error', (err) => {
      console.error('❌ Failed to start process:', err);
      reject(err);
    });
  });
}

run().catch(err => {
  console.error('💥 Fatal error during setup:', err);
  process.exit(1);
});
