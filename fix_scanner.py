from pathlib import Path

root = Path(__file__).resolve().parent
file_path = root / 'web-version' / 'src' / 'lib' / 'comprehensive-scanner.ts'

if not file_path.is_file():
    raise SystemExit(f'Missing scanner file: {file_path}')

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Fix Clickjacking
old_block = """        if (missesXFO && missesCSPFrame) {
          // ELITE BUG BOUNTY FIX 2.0 (State-Change Enforcer): Triagers demand PROOF of a state-changing action.
          // A page without forms, buttons, or password inputs cannot cause a sensitive state change.
          const hasStateChangingElements = /<form|<button|type=["']submit["']|type=["']button["']|type=["']password["']/i.test(page.body);
          
          const isSensitivePage = ['login', 'account', 'profile', 'settings', 'admin', 'dashboard', 'password', 'delete', 'billing', 'api', 'v1'].some(k => page.url.toLowerCase().includes(k)) || 
                                  ['change password', 'delete account', 'update profile', 'payment method', 'two-factor'].some(k => page.body.toLowerCase().includes(k));

          // If the page doesn't even have a button/form, it's categorically N/A for Clickjacking impact
          if (!isSensitivePage || !hasStateChangingElements) return; // Skip non-interactive noise

          // VULNERABILITY CHAINING: Check for CSRF Token absence on this sensitive page
          const lacksCSRF = !page.body.toLowerCase().includes('csrf') && !page.body.toLowerCase().includes('xsrf');
          const chainedSeverity = lacksCSRF ? 'Critical' : 'High';
          const chainedImpact = lacksCSRF ? 
            'CRITICAL BUSINESS IMPACT: Full Account Takeover (ATO) and unauthorized state-changing actions (Clickjacking chained with CSRF). Attacker can force authenticated victims to silently delete accounts or transfer PII without interaction constraints.' : 
            'HIGH BUSINESS IMPACT: Covert execution of sensitive actions via UI Redressing. Attackers can trick authenticated users into invisible administrative or account modification buttons.';"""

new_block = """        if (missesXFO && missesCSPFrame) {
          const isGH = (page.headers['server'] || '').toLowerCase().includes('github.com') || this.targetUrl.includes('github.io');
          const hasPwd = page.body.toLowerCase().includes('type="password"');
          const isSens = ['settings', 'account', 'admin', 'billing', 'profile'].some(k => page.url.toLowerCase().includes(k));
          
          if (isGH && !hasPwd && !isSens) return;

          const lacksCSRF = !page.body.toLowerCase().includes('csrf') && !page.body.toLowerCase().includes('xsrf');
          const finalSev = (hasPwd || isSens) ? (lacksCSRF ? 'Critical' : 'High') : 'Medium';
          const finalImpact = finalSev === 'Critical' ? 'Critical Account Takeover potential.' : 'Unauthorized UI actions.';"""

content = content.replace(old_block.replace('\n', '\r\n'), new_block.replace('\n', '\r\n'))
content = content.replace(old_block, new_block)

# 2. Fix the variable usages
content = content.replace('severity: chainedSeverity', 'severity: finalSev')
content = content.replace('cvssScore: lacksCSRF ? 8.8 : 6.8', 'cvssScore: finalSev === "Critical" ? 8.8 : 6.5')
content = content.replace('impact: chainedImpact', 'impact: finalImpact')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Replacement successful")
