import chalk from 'chalk';

const base = 'http://localhost:3000';

console.log('');
console.log(chalk.green.bold('[READY]') + ' Web scanner UI is starting or already listening.');
console.log(chalk.white('  - Dashboard:     ') + chalk.cyan(base));
console.log(chalk.white('  - Modules hub:   ') + chalk.cyan(`${base}/modules`));
console.log('');
