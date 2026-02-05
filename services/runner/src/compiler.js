export function compileToPlaywright(commands) {
  const lines = [
    "import { test, expect } from '@playwright/test';",
    '',
    "test('generated test', async ({ page }) => {",
  ];

  for (const command of commands) {
    switch (command.action) {
      case 'navigate':
        lines.push(`  await page.goto('${command.url}');`);
        break;
      case 'click':
        lines.push(`  await page.getByRole('button', { name: '${command.text}' }).click();`);
        break;
      case 'fill':
        lines.push(`  await page.getByLabel('${command.label}').fill('${command.value}');`);
        break;
      case 'assert':
        if (command.condition === 'visible') {
          lines.push(`  await expect(page.getByText('${command.value}')).toBeVisible();`);
        }
        break;
      default:
        lines.push(`  // Unsupported command: ${JSON.stringify(command)}`);
    }
  }

  lines.push('});');
  return lines.join('\n');
}
