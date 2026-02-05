export type SupportedLanguage = 'id' | 'en';

export interface ParsedCommand {
  action: 'navigate' | 'click' | 'fill' | 'assert';
  target: 'page' | 'button' | 'input' | 'text';
  text?: string;
  label?: string;
  value?: string;
  condition?: 'visible';
  url?: string;
}
