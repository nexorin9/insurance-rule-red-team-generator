#!/usr/bin/env node
import { program } from 'commander';
import { execSync } from 'child_process';
import * as path from 'path';

program
  .name('insurance-rule-red-team')
  .description('医保稽核规则反向测试用例生成器 CLI')
  .version('1.0.0')
  .option('-r, --rules <path>', '规则文件路径', 'src/rules/medical_insurance_rules.yaml')
  .option('-o, --output <path>', '输出文件路径')
  .option('-f, --format <format>', '输出格式 (cli|html)', 'cli')
  .option('-p, --prioritize', '按优先级排序')
  .parse(process.argv);

const opts = program.opts();
const format = opts.format === 'html' ? 'html' : 'cli';
const prioritize = opts.prioritize ? '--prioritize' : '';
const output = opts.output ? `-o ${opts.output}` : '';


try {
  const result = execSync(
    `python3 src/main.py -r "${opts.rules}" -f ${format} ${prioritize} ${output}`,
    { cwd: path.join(__dirname, '..'), encoding: 'utf-8' }
  );
  console.log(result);
} catch (e) {
  console.error('Error:', e.message);
  process.exit(1);
}